from __future__ import annotations

import re
import unicodedata
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from typing import Any, Literal, cast

from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy import delete, func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.platform.models import (
    AttendanceIncident,
    AuditLog,
    BriefingAcknowledgement,
    Camouflage,
    ChronoCheck,
    DemoNotification,
    GameField,
    GameMode,
    Match,
    MatchFeedback,
    MatchGameMode,
    MatchObjective,
    MatchRoleQuota,
    Registration,
    RentalPlatform,
    RentalRequest,
    Replica,
    Squad,
    Team,
    User,
    WaitlistEntry,
    utcnow,
)
from app.modules.platform.schemas import (
    CheckinUpdate,
    ForgotPasswordInput,
    LoginRequest,
    MatchInput,
    MatchStatusInput,
    OnboardingInput,
    ProfileInput,
    RegisterInput,
    RegistrationInput,
    RentalValidationInput,
    ReplicaInput,
)
from app.modules.platform.security import (
    CurrentUser,
    OrganizerUser,
    Session,
    create_token,
    hash_password,
    verify_password,
)

router = APIRouter(prefix="/api/v1")
ACTIVE_REGISTRATION_STATES = ("REGISTERED", "PRESENT")


def user_payload(user: User, *, private: bool = True) -> dict[str, Any]:
    data: dict[str, Any] = {
        "id": user.id,
        "alias": user.callsign,
        "callsign": user.callsign,
        "role": user.role,
        "games_played": user.games_played,
        "avatar_url": user.avatar_url,
        "created_at": user.created_at.isoformat(),
    }
    if private:
        data.update(
            {
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "phone": user.phone,
                "usual_team_id": user.usual_team_id,
                "usual_camouflage_id": user.usual_camouflage_id,
                "marketing_consent": user.marketing_consent,
                "email_verified": user.email_verified,
                "is_active": user.is_active,
                "first_game": user.first_game,
                "onboarding_completed_at": user.onboarding_completed_at.isoformat()
                if user.onboarding_completed_at
                else None,
            }
        )
    return data


def replica_payload(replica: Replica) -> dict[str, Any]:
    return {
        "id": replica.id,
        "nickname": replica.nickname,
        "manufacturer": replica.manufacturer,
        "model": replica.model,
        "platform": replica.platform,
        "replica_type": replica.replica_type,
        "category": replica.category,
        "power_fps": replica.power_fps,
        "power_joules": float(replica.power_joules) if replica.power_joules is not None else None,
        "primary": replica.primary,
        "image_url": replica.image_url,
        "notes": replica.notes,
        "created_at": replica.created_at.isoformat(),
    }


async def match_payload(session: AsyncSession, match: Match) -> dict[str, Any]:
    field = await session.get(GameField, match.game_field_id)
    mode_rows = (
        await session.execute(
            select(GameMode, MatchGameMode.order)
            .join(MatchGameMode, MatchGameMode.game_mode_id == GameMode.id)
            .where(MatchGameMode.match_id == match.id)
            .order_by(MatchGameMode.order)
        )
    ).all()
    registered = await session.scalar(
        select(func.count(Registration.id)).where(
            Registration.match_id == match.id, Registration.status.in_(ACTIVE_REGISTRATION_STATES)
        )
    )
    teams = (await session.scalars(select(Team).order_by(Team.id))).all()
    role_rows = (
        await session.scalars(
            select(MatchRoleQuota)
            .where(MatchRoleQuota.match_id == match.id)
            .order_by(MatchRoleQuota.team_id, MatchRoleQuota.role)
        )
    ).all()
    roles = []
    for quota in role_rows:
        used = await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match.id,
                Registration.team_id == quota.team_id,
                Registration.role == quota.role,
                Registration.status.in_(ACTIVE_REGISTRATION_STATES),
            )
        )
        roles.append(
            {
                "team_id": quota.team_id,
                "role": quota.role,
                "limit": quota.limit,
                "used": used or 0,
                "available": max(quota.limit - (used or 0), 0),
            }
        )
    return {
        "id": match.id,
        "title": match.title,
        "slug": match.slug,
        "type": match.type,
        "description": match.description,
        "short_description": match.short_description,
        "story": match.story,
        "briefing": match.briefing,
        "objectives": match.objectives,
        "specific_rules": match.specific_rules,
        "date": match.date.isoformat(),
        "start_time": match.start_time.strftime("%H:%M"),
        "field_open_time": match.field_open_time.strftime("%H:%M"),
        "chrono_start_time": match.chrono_start_time.strftime("%H:%M"),
        "briefing_time": match.briefing_time.strftime("%H:%M"),
        "expected_end_time": match.expected_end_time.strftime("%H:%M"),
        "capacity": match.capacity,
        "registered": registered or 0,
        "available": max(match.capacity - (registered or 0), 0),
        "price": float(match.price),
        "status": match.status,
        "cover_image": match.cover_image,
        "registration_deadline": match.registration_deadline.isoformat(),
        "cancellation_deadline": match.cancellation_deadline.isoformat(),
        "phases": match.phases,
        "documents": match.documents,
        "aar_published": match.aar_published,
        "field": {
            "id": field.id,
            "name": field.name,
            "slug": field.slug,
            "description": field.description,
            "locality": field.locality,
            "province": field.province,
            "postal_code": field.postal_code,
            "latitude": float(field.latitude),
            "longitude": float(field.longitude),
            "google_maps_url": field.google_maps_url,
            "image_url": field.image_url,
            "active": field.active,
            "location": field.location,
            "coordinates": field.coordinates,
            "arrival_instructions": field.arrival_instructions,
            "specific_rules": field.specific_rules,
            "external_location_url": field.external_location_url,
        }
        if field
        else None,
        "modes": [
            {
                "id": mode.id,
                "name": mode.name,
                "description": mode.description,
                "rules": mode.rules,
                "order": order,
            }
            for mode, order in mode_rows
        ],
        "teams": [
            {
                "id": team.id,
                "name": team.name,
                "slug": team.slug,
                "description": team.description,
                "color": team.color,
            }
            for team in teams
        ],
        "role_quotas": roles,
    }


async def registration_payload(
    session: AsyncSession, registration: Registration, *, admin: bool = False
) -> dict[str, Any]:
    user = await session.get(User, registration.user_id)
    match = await session.get(Match, registration.match_id)
    field = await session.get(GameField, match.game_field_id) if match else None
    team = await session.get(Team, registration.team_id)
    camouflage = await session.get(Camouflage, registration.camouflage_id)
    replica = (
        await session.get(Replica, registration.replica_id) if registration.replica_id else None
    )
    rental_request = await session.scalar(
        select(RentalRequest).where(RentalRequest.registration_id == registration.id)
    )
    rental_platform = (
        await session.get(RentalPlatform, rental_request.platform_id) if rental_request else None
    )
    squad = await session.get(Squad, registration.squad_id) if registration.squad_id else None
    squad_leader = (
        await session.get(User, squad.leader_user_id) if squad and squad.leader_user_id else None
    )
    objectives = (
        await session.scalars(
            select(MatchObjective)
            .where(
                MatchObjective.match_id == registration.match_id,
                or_(
                    MatchObjective.squad_id == registration.squad_id,
                    MatchObjective.side_id == registration.team_id,
                    MatchObjective.squad_id.is_(None) & MatchObjective.side_id.is_(None),
                ),
            )
            .order_by(MatchObjective.order)
        )
    ).all()
    briefing_read = await session.scalar(
        select(BriefingAcknowledgement).where(
            BriefingAcknowledgement.match_id == registration.match_id,
            BriefingAcknowledgement.user_id == registration.user_id,
        )
    )
    chrono = await session.scalar(
        select(ChronoCheck)
        .where(
            ChronoCheck.match_id == registration.match_id,
            ChronoCheck.user_id == registration.user_id,
        )
        .order_by(ChronoCheck.checked_at.desc())
    )
    feedback = await session.scalar(
        select(MatchFeedback).where(
            MatchFeedback.match_id == registration.match_id,
            MatchFeedback.user_id == registration.user_id,
        )
    )
    incidents = (
        await session.scalars(
            select(AttendanceIncident)
            .where(AttendanceIncident.user_id == registration.user_id)
            .order_by(AttendanceIncident.created_at.desc())
        )
    ).all()
    audit_rows = (
        await session.execute(
            select(AuditLog, User.email)
            .join(User, User.id == AuditLog.actor_id)
            .where(AuditLog.registration_id == registration.id)
            .order_by(AuditLog.created_at.desc())
            .limit(8)
        )
    ).all()
    payload: dict[str, Any] = {
        "id": registration.id,
        "match_id": registration.match_id,
        "match": {
            "id": match.id,
            "title": match.title,
            "slug": match.slug,
            "date": match.date.isoformat(),
            "start_time": match.start_time.strftime("%H:%M"),
            "field_open_time": match.field_open_time.strftime("%H:%M"),
            "chrono_start_time": match.chrono_start_time.strftime("%H:%M"),
            "briefing_time": match.briefing_time.strftime("%H:%M"),
            "expected_end_time": match.expected_end_time.strftime("%H:%M"),
            "price": float(match.price),
            "type": match.type,
            "status": match.status,
            "briefing": match.briefing,
            "story": match.story,
            "specific_rules": match.specific_rules,
            "documents": match.documents,
            "field_name": field.name if field else "Terradillos 2.0",
            "field_locality": field.locality if field else "Terradillos, Salamanca",
            "google_maps_url": field.google_maps_url if field else None,
            "arrival_instructions": field.arrival_instructions if field else None,
            "cancellation_deadline": match.cancellation_deadline.isoformat(),
        }
        if match
        else None,
        "team": {"id": team.id, "name": team.name, "slug": team.slug} if team else None,
        "camouflage": {"id": camouflage.id, "name": camouflage.name} if camouflage else None,
        "role": registration.role,
        "squad": {
            "id": squad.id,
            "name": squad.name,
            "leader": user_payload(squad_leader, private=False) if squad_leader else None,
        }
        if squad
        else None,
        "objectives": [
            {
                "id": objective.id,
                "title": objective.title,
                "description": objective.description,
                "status": objective.status,
                "order": objective.order,
            }
            for objective in objectives
        ],
        "briefing_read_at": briefing_read.read_at.isoformat() if briefing_read else None,
        "feedback_submitted": feedback is not None,
        "chrono": {
            "id": chrono.id,
            "role": chrono.role,
            "measured_joules": float(chrono.measured_joules),
            "measured_fps": chrono.measured_fps,
            "bb_weight": float(chrono.bb_weight) if chrono.bb_weight is not None else None,
            "status": chrono.status,
            "checked_at": chrono.checked_at.isoformat(),
        }
        if chrono
        else None,
        "replica": replica_payload(replica) if replica else None,
        "status": registration.status,
        "payment_status": registration.payment_status,
        "rental_status": registration.rental_status,
        "rental": {
            "id": rental_request.id,
            "status": rental_request.status,
            "platform": {"id": rental_platform.id, "name": rental_platform.name}
            if rental_platform
            else None,
            "notes": rental_request.notes,
        }
        if rental_request
        else None,
        "total": float(match.price + (Decimal("20.00") if rental_request else Decimal("0.00")))
        if match
        else 0,
        "checked_in_at": registration.checked_in_at.isoformat()
        if registration.checked_in_at
        else None,
        "paid_at": registration.paid_at.isoformat() if registration.paid_at else None,
        "notes": registration.notes,
        "incidents": [
            {
                "id": item.id,
                "type": item.type,
                "notes": item.notes,
                "created_at": item.created_at.isoformat(),
            }
            for item in incidents
        ],
        "audit": [
            {
                "id": item.id,
                "action": item.action,
                "detail": item.detail,
                "actor_email": email,
                "created_at": item.created_at.isoformat(),
            }
            for item, email in audit_rows
        ],
    }
    if user:
        payload["user"] = user_payload(user, private=admin)
    return payload


@router.post("/auth/register", tags=["auth"], status_code=status.HTTP_201_CREATED)
async def register_player(data: RegisterInput, session: Session) -> dict[str, Any]:
    email = data.email.lower()
    callsign = " ".join(data.callsign.split())

    if await session.scalar(select(User.id).where(func.lower(User.email) == email)):
        raise HTTPException(status_code=409, detail="Ya existe una cuenta con este email.")
    if await session.scalar(select(User.id).where(func.lower(User.callsign) == callsign.lower())):
        raise HTTPException(status_code=409, detail="Este alias ya está en uso.")

    user = User(
        email=email,
        hashed_password=hash_password(data.password),
        role="PLAYER",
        alias=callsign,
        callsign=callsign,
        first_name=data.first_name,
        last_name=data.last_name,
        phone=data.phone,
        marketing_consent=data.marketing_consent,
        privacy_accepted_at=utcnow(),
        is_active=True,
        email_verified=False,
        first_game=data.first_game,
        games_played=0,
    )
    session.add(user)
    try:
        await session.commit()
    except IntegrityError as exc:
        await session.rollback()
        if await session.scalar(select(User.id).where(func.lower(User.email) == email)):
            detail = "Ya existe una cuenta con este email."
        else:
            detail = "Este alias ya está en uso."
        raise HTTPException(status_code=409, detail=detail) from exc
    await session.refresh(user)
    return {"access_token": create_token(user), "token_type": "bearer", "user": user_payload(user)}


@router.post("/auth/login", tags=["auth"])
async def login(data: LoginRequest, session: Session) -> dict[str, Any]:
    user = await session.scalar(select(User).where(func.lower(User.email) == data.email.lower()))
    if (
        user is None
        or not user.is_active
        or not verify_password(data.password, user.hashed_password)
    ):
        raise HTTPException(status_code=401, detail="Email o contraseña incorrectos")
    return {"access_token": create_token(user), "token_type": "bearer", "user": user_payload(user)}


@router.post("/auth/forgot-password", tags=["auth"])
async def forgot_password(data: ForgotPasswordInput) -> dict[str, str]:
    # The demo deliberately returns the same result whether the account exists or not.
    return {
        "message": "Si existe una cuenta con ese email, recibirás instrucciones para recuperar el acceso."
    }


@router.get("/auth/me", tags=["auth"])
async def me(user: CurrentUser, session: Session) -> dict[str, Any]:
    incidents = await session.scalar(
        select(func.count(AttendanceIncident.id)).where(AttendanceIncident.user_id == user.id)
    )
    replicas = await session.scalar(
        select(func.count(Replica.id)).where(Replica.user_id == user.id)
    )
    return {**user_payload(user), "incident_count": incidents or 0, "replica_count": replicas or 0}


@router.patch("/users/me", tags=["users"])
async def update_profile(data: ProfileInput, user: CurrentUser, session: Session) -> dict[str, Any]:
    callsign = " ".join(data.callsign.split())
    duplicate = await session.scalar(
        select(User.id).where(
            User.id != user.id,
            func.lower(User.callsign) == callsign.lower(),
        )
    )
    if duplicate:
        raise HTTPException(status_code=409, detail="Este alias ya está en uso.")
    user.callsign = callsign
    user.alias = callsign
    user.first_name = data.first_name
    user.last_name = data.last_name
    user.phone = data.phone
    if "first_game" in data.model_fields_set:
        user.first_game = data.first_game
    user.updated_at = utcnow()
    try:
        await session.commit()
    except IntegrityError as exc:
        await session.rollback()
        raise HTTPException(status_code=409, detail="Este alias ya está en uso.") from exc
    await session.refresh(user)
    return user_payload(user)


@router.post("/users/me/onboarding", tags=["users"])
async def complete_onboarding(
    data: OnboardingInput, user: CurrentUser, session: Session
) -> dict[str, Any]:
    user.onboarding_completed_at = utcnow() if data.completed else None
    await session.commit()
    return user_payload(user)


@router.get("/matches", tags=["matches"])
async def list_matches(session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(Match)
            .where(
                Match.status.in_(("PUBLISHED", "REGISTRATION_OPEN", "FULL")),
                ~Match.slug.startswith("partida-hoy-"),
            )
            .order_by(Match.date)
        )
    ).all()
    return [await match_payload(session, row) for row in rows]


@router.get("/matches/{match_ref}", tags=["matches"])
async def match_detail(match_ref: str, session: Session) -> dict[str, Any]:
    match = (
        await session.get(Match, int(match_ref))
        if match_ref.isdigit()
        else await session.scalar(select(Match).where(Match.slug == match_ref))
    )
    if match is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    return await match_payload(session, match)


@router.get("/game-modes", tags=["game-modes"])
async def game_modes(session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(GameMode).where(GameMode.active.is_(True)).order_by(GameMode.name)
        )
    ).all()
    return [
        {
            "id": row.id,
            "name": row.name,
            "description": row.description,
            "rules": row.rules,
            "active": row.active,
        }
        for row in rows
    ]


@router.get("/camouflages", tags=["camouflages"])
async def camouflages(session: Session) -> list[dict[str, Any]]:
    teams = {team.id: team for team in (await session.scalars(select(Team))).all()}
    rows = (
        await session.scalars(
            select(Camouflage)
            .where(Camouflage.active.is_(True))
            .order_by(Camouflage.side, Camouflage.name)
        )
    ).all()
    return [
        {
            "id": row.id,
            "name": row.name,
            "family": row.family,
            "side": row.side,
            "active": row.active,
            "description": row.description,
            "image_url": row.image_url,
            "recommended_team": {
                "id": teams[row.recommended_team_id].id,
                "name": teams[row.recommended_team_id].name,
                "slug": teams[row.recommended_team_id].slug,
            },
        }
        for row in rows
    ]


@router.get("/rentals/platforms", tags=["rentals"])
async def rental_platforms(session: Session) -> list[dict[str, Any]]:
    rows = (await session.scalars(select(RentalPlatform).order_by(RentalPlatform.id))).all()
    return [
        {
            "id": row.id,
            "name": row.name,
            "description": row.description,
            "image_url": row.image_url,
            "units_available": row.units_available,
            "status": row.status,
            "notes": row.notes,
            "contents": [item.strip() for item in row.contents.split("|") if item.strip()],
            "configuration_complete": row.configuration_complete,
        }
        for row in rows
    ]


@router.get("/replicas", tags=["replicas"])
async def list_replicas(user: CurrentUser, session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(Replica)
            .where(Replica.user_id == user.id)
            .order_by(Replica.primary.desc(), Replica.created_at.desc())
        )
    ).all()
    return [replica_payload(row) for row in rows]


@router.post("/replicas", status_code=status.HTTP_201_CREATED, tags=["replicas"])
async def create_replica(data: ReplicaInput, user: CurrentUser, session: Session) -> dict[str, Any]:
    if data.primary:
        for row in (await session.scalars(select(Replica).where(Replica.user_id == user.id))).all():
            row.primary = False
    replica = Replica(user_id=user.id, **data.model_dump())
    session.add(replica)
    await session.commit()
    await session.refresh(replica)
    return replica_payload(replica)


@router.put("/replicas/{replica_id}", tags=["replicas"])
async def update_replica(
    replica_id: int, data: ReplicaInput, user: CurrentUser, session: Session
) -> dict[str, Any]:
    replica = await session.get(Replica, replica_id)
    if replica is None or replica.user_id != user.id:
        raise HTTPException(status_code=404, detail="Réplica no encontrada")
    if data.primary:
        for row in (
            await session.scalars(
                select(Replica).where(Replica.user_id == user.id, Replica.id != replica.id)
            )
        ).all():
            row.primary = False
    for key, value in data.model_dump().items():
        setattr(replica, key, value)
    await session.commit()
    await session.refresh(replica)
    return replica_payload(replica)


@router.delete("/replicas/{replica_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["replicas"])
async def delete_replica(replica_id: int, user: CurrentUser, session: Session) -> None:
    replica = await session.get(Replica, replica_id)
    if replica is None or replica.user_id != user.id:
        raise HTTPException(status_code=404, detail="Réplica no encontrada")
    used = await session.scalar(
        select(func.count(Registration.id)).where(Registration.replica_id == replica.id)
    )
    if used:
        raise HTTPException(status_code=409, detail="Esta réplica está vinculada a una inscripción")
    await session.delete(replica)
    await session.commit()


@router.post(
    "/matches/{match_id}/registrations", status_code=status.HTTP_201_CREATED, tags=["registrations"]
)
async def register(
    match_id: int, data: RegistrationInput, user: CurrentUser, session: Session
) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    if match is None or match.status != "REGISTRATION_OPEN":
        raise HTTPException(status_code=409, detail="La inscripción no está abierta")
    existing = await session.scalar(
        select(Registration).where(
            Registration.match_id == match.id,
            Registration.user_id == user.id,
            Registration.status.in_(ACTIVE_REGISTRATION_STATES),
        )
    )
    if existing:
        raise HTTPException(status_code=409, detail="Ya tienes plaza en esta partida")
    count = await session.scalar(
        select(func.count(Registration.id)).where(
            Registration.match_id == match.id, Registration.status.in_(ACTIVE_REGISTRATION_STATES)
        )
    )
    if (count or 0) >= match.capacity:
        raise HTTPException(status_code=409, detail="La partida está completa")
    camouflage = await session.get(Camouflage, data.camouflage_id)
    if camouflage is None:
        raise HTTPException(status_code=422, detail="Selecciona una uniformidad válida")
    team_id = data.team_id or camouflage.recommended_team_id
    team = await session.get(Team, team_id)
    if team is None:
        raise HTTPException(status_code=422, detail="Equipo no válido")
    if data.replica_id:
        replica = await session.get(Replica, data.replica_id)
        if replica is None or replica.user_id != user.id:
            raise HTTPException(status_code=422, detail="Réplica no válida")
    if data.role != "FUSILERO":
        quota = await session.scalar(
            select(MatchRoleQuota).where(
                MatchRoleQuota.match_id == match.id,
                MatchRoleQuota.team_id == team.id,
                MatchRoleQuota.role == data.role,
            )
        )
        used = await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match.id,
                Registration.team_id == team.id,
                Registration.role == data.role,
                Registration.status.in_(ACTIVE_REGISTRATION_STATES),
            )
        )
        if quota is None or (used or 0) >= quota.limit:
            raise HTTPException(status_code=409, detail=f"{data.role} completo para {team.name}")
    if data.rental_needed and not data.rental_platform_id:
        raise HTTPException(status_code=422, detail="Selecciona una plataforma de alquiler")
    registration = Registration(
        user_id=user.id,
        match_id=match.id,
        camouflage_id=camouflage.id,
        team_id=team.id,
        role=data.role,
        replica_id=data.replica_id,
        rental_status="PENDING" if data.rental_needed else "NO",
        notes=data.notes,
    )
    session.add(registration)
    await session.flush()
    if data.rental_needed:
        platform = await session.get(RentalPlatform, data.rental_platform_id)
        if (
            platform is None
            or platform.status != "AVAILABLE"
            or not platform.configuration_complete
        ):
            raise HTTPException(
                status_code=409, detail="La plataforma de alquiler no está disponible"
            )
        session.add(
            RentalRequest(
                registration_id=registration.id,
                platform_id=platform.id,
                birth_date=data.rental_birth_date,
                notes=data.rental_notes,
            )
        )
    await session.commit()
    await session.refresh(registration)
    return await registration_payload(session, registration)


@router.post("/matches/{match_id}/waitlist", status_code=status.HTTP_201_CREATED, tags=["waitlist"])
async def join_waitlist(
    match_id: int, data: RegistrationInput, user: CurrentUser, session: Session
) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    if match is None or match.status not in {"REGISTRATION_OPEN", "FULL"}:
        raise HTTPException(status_code=409, detail="La lista de espera no está abierta")
    count = await session.scalar(
        select(func.count(Registration.id)).where(
            Registration.match_id == match.id,
            Registration.status.in_(ACTIVE_REGISTRATION_STATES),
        )
    )
    if (count or 0) < match.capacity:
        raise HTTPException(status_code=409, detail="Aún quedan plazas; confirma tu inscripción")
    existing_registration = await session.scalar(
        select(Registration.id).where(
            Registration.match_id == match.id,
            Registration.user_id == user.id,
            Registration.status.in_(ACTIVE_REGISTRATION_STATES),
        )
    )
    if existing_registration:
        raise HTTPException(status_code=409, detail="Ya tienes plaza en esta partida")
    existing = await session.scalar(
        select(WaitlistEntry).where(
            WaitlistEntry.match_id == match.id,
            WaitlistEntry.user_id == user.id,
        )
    )
    if existing and existing.status == "WAITING":
        raise HTTPException(status_code=409, detail="Ya estás en la lista de espera")
    camouflage = await session.get(Camouflage, data.camouflage_id)
    if camouflage is None:
        raise HTTPException(status_code=422, detail="Selecciona una uniformidad válida")
    team_id = data.team_id or camouflage.recommended_team_id
    if await session.get(Team, team_id) is None:
        raise HTTPException(status_code=422, detail="Bando no válido")
    if data.replica_id:
        replica = await session.get(Replica, data.replica_id)
        if replica is None or replica.user_id != user.id:
            raise HTTPException(status_code=422, detail="Réplica no válida")
    if data.rental_needed and not data.rental_platform_id:
        raise HTTPException(status_code=422, detail="Selecciona una plataforma de alquiler")
    if data.rental_needed:
        platform = await session.get(RentalPlatform, data.rental_platform_id)
        if (
            platform is None
            or platform.status != "AVAILABLE"
            or not platform.configuration_complete
        ):
            raise HTTPException(
                status_code=409, detail="La plataforma de alquiler no está disponible"
            )
    entry = existing or WaitlistEntry(user_id=user.id, match_id=match.id)
    entry.camouflage_id = camouflage.id
    entry.team_id = team_id
    entry.role = data.role
    entry.replica_id = data.replica_id
    entry.rental_needed = data.rental_needed
    entry.rental_platform_id = data.rental_platform_id
    entry.rental_birth_date = data.rental_birth_date
    entry.rental_notes = data.rental_notes
    entry.notes = data.notes
    entry.status = "WAITING"
    entry.promoted_registration_id = None
    entry.promoted_at = None
    session.add(entry)
    await session.commit()
    await session.refresh(entry)
    position = await session.scalar(
        select(func.count(WaitlistEntry.id)).where(
            WaitlistEntry.match_id == match.id,
            WaitlistEntry.status == "WAITING",
            WaitlistEntry.created_at <= entry.created_at,
        )
    )
    return {
        "id": entry.id,
        "match_id": match.id,
        "match_title": match.title,
        "status": entry.status,
        "position": position or 1,
        "created_at": entry.created_at.isoformat(),
    }


@router.get("/waitlist/me", tags=["waitlist"])
async def my_waitlist(user: CurrentUser, session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(WaitlistEntry)
            .where(WaitlistEntry.user_id == user.id)
            .order_by(WaitlistEntry.created_at.desc())
        )
    ).all()
    result: list[dict[str, Any]] = []
    for row in rows:
        match = await session.get(Match, row.match_id)
        position = None
        if row.status == "WAITING":
            position = await session.scalar(
                select(func.count(WaitlistEntry.id)).where(
                    WaitlistEntry.match_id == row.match_id,
                    WaitlistEntry.status == "WAITING",
                    WaitlistEntry.created_at <= row.created_at,
                )
            )
        result.append(
            {
                "id": row.id,
                "match_id": row.match_id,
                "match_title": match.title if match else "Partida",
                "match_slug": match.slug if match else "",
                "match_date": match.date.isoformat() if match else None,
                "status": row.status,
                "position": position,
                "promoted_registration_id": row.promoted_registration_id,
                "created_at": row.created_at.isoformat(),
            }
        )
    return result


@router.get("/registrations/me", tags=["registrations"])
async def my_registrations(user: CurrentUser, session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(Registration)
            .where(Registration.user_id == user.id)
            .order_by(Registration.created_at.desc())
        )
    ).all()
    return [await registration_payload(session, row) for row in rows]


@router.get("/registrations/{registration_id}", tags=["registrations"])
async def registration_detail(
    registration_id: int, user: CurrentUser, session: Session
) -> dict[str, Any]:
    registration = await session.get(Registration, registration_id)
    if registration is None or (
        registration.user_id != user.id and user.role not in {"ORGANIZER", "ADMIN"}
    ):
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
    return await registration_payload(
        session, registration, admin=user.role in {"ORGANIZER", "ADMIN"}
    )


@router.post("/registrations/{registration_id}/cancel", tags=["registrations"])
async def cancel_registration(
    registration_id: int, user: CurrentUser, session: Session
) -> dict[str, Any]:
    registration = await session.get(Registration, registration_id)
    if registration is None or registration.user_id != user.id:
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
    if registration.status not in ACTIVE_REGISTRATION_STATES:
        raise HTTPException(status_code=409, detail="Esta inscripción ya no está activa")
    match = await session.get(Match, registration.match_id)
    late = bool(match and datetime.now() > match.cancellation_deadline)
    registration.status = "LATE_CANCELLATION" if late else "CANCELLED_ON_TIME"
    if late:
        session.add(
            AttendanceIncident(
                user_id=user.id,
                match_id=registration.match_id,
                type="LATE_CANCELLATION",
                notes="Cancelación realizada por el jugador fuera del plazo.",
            )
        )
    if match:
        await promote_next_waitlist(session, match)
    await session.commit()
    return await registration_payload(session, registration)


async def promote_next_waitlist(session: AsyncSession, match: Match) -> Registration | None:
    count = await session.scalar(
        select(func.count(Registration.id)).where(
            Registration.match_id == match.id,
            Registration.status.in_(ACTIVE_REGISTRATION_STATES),
        )
    )
    if (count or 0) >= match.capacity:
        return None
    entry = await session.scalar(
        select(WaitlistEntry)
        .where(WaitlistEntry.match_id == match.id, WaitlistEntry.status == "WAITING")
        .order_by(WaitlistEntry.created_at, WaitlistEntry.id)
    )
    if entry is None:
        if match.status == "FULL":
            match.status = "REGISTRATION_OPEN"
        return None
    registration = Registration(
        user_id=entry.user_id,
        match_id=entry.match_id,
        camouflage_id=entry.camouflage_id,
        team_id=entry.team_id,
        role=entry.role,
        replica_id=entry.replica_id,
        rental_status="PENDING" if entry.rental_needed else "NO",
        notes=entry.notes,
    )
    session.add(registration)
    await session.flush()
    if entry.rental_needed and entry.rental_platform_id:
        session.add(
            RentalRequest(
                registration_id=registration.id,
                platform_id=entry.rental_platform_id,
                birth_date=entry.rental_birth_date,
                notes=entry.rental_notes,
            )
        )
    entry.status = "PROMOTED"
    entry.promoted_registration_id = registration.id
    entry.promoted_at = utcnow()
    session.add(
        DemoNotification(
            user_id=entry.user_id,
            kind="WAITLIST_PROMOTED",
            title="Ya tienes plaza",
            body=f"Se ha liberado una plaza en {match.title}. Tu inscripción ya está confirmada.",
        )
    )
    return registration


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")


async def create_match_record(session: AsyncSession, data: MatchInput) -> Match:
    field = await session.scalar(select(GameField).order_by(GameField.id))
    if field is None:
        raise HTTPException(status_code=500, detail="No hay campo configurado")
    base_slug = f"{slugify(data.title)}-{data.date.isoformat()}"
    slug = base_slug
    suffix = 2
    while await session.scalar(select(Match.id).where(Match.slug == slug)):
        slug = f"{base_slug}-{suffix}"
        suffix += 1
    price = (
        data.price
        if data.price is not None
        else Decimal("10.00" if data.type == "STANDARD" else "15.00")
    )
    cancellation = data.cancellation_deadline or datetime.combine(
        data.date - timedelta(days=1), data.start_time
    )
    registration_deadline = data.registration_deadline or datetime.combine(
        data.date - timedelta(days=1), time(22, 0)
    )
    match = Match(
        title=data.title,
        slug=slug,
        type=data.type,
        description=data.description,
        short_description=data.short_description,
        story=data.story,
        briefing=data.briefing,
        objectives=data.objectives,
        specific_rules=data.specific_rules,
        game_field_id=field.id,
        date=data.date,
        start_time=data.start_time,
        field_open_time=data.field_open_time,
        chrono_start_time=data.chrono_start_time,
        briefing_time=data.briefing_time,
        expected_end_time=data.expected_end_time,
        capacity=data.capacity,
        price=price,
        status=data.status,
        cover_image="/images/event-black-ridge.png"
        if data.type == "SCRIPTED"
        else "/images/hero-squad.png",
        registration_deadline=registration_deadline,
        cancellation_deadline=cancellation,
        phases=data.phases,
        documents=data.documents,
    )
    session.add(match)
    await session.flush()
    mode_ids = data.game_mode_ids
    if not mode_ids:
        default_names = ["Mata Mata", "Baja Confirmada", "Demolición"]
        mode_ids = list(
            (
                await session.scalars(
                    select(GameMode.id)
                    .where(GameMode.name.in_(default_names))
                    .order_by(GameMode.id)
                )
            ).all()
        )
    session.add_all(
        [
            MatchGameMode(match_id=match.id, game_mode_id=mode_id, order=index + 1)
            for index, mode_id in enumerate(mode_ids[:3])
        ]
    )
    teams = (await session.scalars(select(Team))).all()
    role_limits = (
        ("APOYO", data.support_limit),
        ("DMR", data.dmr_limit),
        ("SNIPER", data.sniper_limit),
    )
    for team in teams:
        for role, limit in role_limits:
            session.add(MatchRoleQuota(match_id=match.id, team_id=team.id, role=role, limit=limit))
    return match


@router.get("/admin/today", tags=["admin"])
async def admin_today(_: OrganizerUser, session: Session) -> dict[str, Any]:
    match = await session.scalar(
        select(Match)
        .where(Match.date == date.today(), Match.status != "CANCELLED")
        .order_by(Match.start_time)
    )
    if match is None:
        match = (
            await session.scalar(
                select(Match)
                .where(Match.status != "CANCELLED")
                .order_by(func.abs(func.julianday(Match.date) - func.julianday(date.today())))
            )
            if session.bind and session.bind.dialect.name == "sqlite"
            else await session.scalar(
                select(Match).where(Match.status != "CANCELLED").order_by(Match.date)
            )
        )
    if match is None:
        return {"match": None, "stats": None}
    return {
        "match": await match_payload(session, match),
        "stats": await checkin_stats(session, match.id),
    }


async def checkin_stats(session: AsyncSession, match_id: int) -> dict[str, int]:
    total = (
        await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match_id,
                Registration.status.in_(ACTIVE_REGISTRATION_STATES),
            )
        )
        or 0
    )
    present = (
        await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match_id, Registration.status == "PRESENT"
            )
        )
        or 0
    )
    paid = (
        await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match_id,
                Registration.payment_status == "PAID_CASH",
                Registration.status.in_(ACTIVE_REGISTRATION_STATES),
            )
        )
        or 0
    )
    rentals_pending = (
        await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match_id,
                Registration.rental_status.in_(("PENDING", "APPROVED", "VALIDATED")),
            )
        )
        or 0
    )
    no_shows = (
        await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match_id, Registration.status == "NO_SHOW"
            )
        )
        or 0
    )
    chrono_completed = (
        await session.scalar(
            select(func.count(func.distinct(ChronoCheck.user_id))).where(
                ChronoCheck.match_id == match_id,
                ChronoCheck.status.in_(("PASS", "FAIL", "REVIEW")),
            )
        )
        or 0
    )
    return {
        "total": total,
        "present": present,
        "pending_arrival": max(total - present, 0),
        "paid": paid,
        "pending_payment": max(total - paid, 0),
        "rentals_pending": rentals_pending,
        "no_shows": no_shows,
        "chrono_completed": chrono_completed,
        "chrono_pending": max(total - chrono_completed, 0),
    }


@router.get("/admin/matches", tags=["admin"])
async def admin_matches(_: OrganizerUser, session: Session) -> list[dict[str, Any]]:
    rows = (await session.scalars(select(Match).order_by(Match.date))).all()
    return [await match_payload(session, row) for row in rows]


@router.post("/admin/matches", status_code=status.HTTP_201_CREATED, tags=["admin"])
async def admin_create_match(
    data: MatchInput, _: OrganizerUser, session: Session
) -> dict[str, Any]:
    match = await create_match_record(session, data)
    await session.commit()
    await session.refresh(match)
    return await match_payload(session, match)


@router.put("/admin/matches/{match_id}", tags=["admin"])
async def admin_update_match(
    match_id: int, data: MatchInput, actor: OrganizerUser, session: Session
) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    if match is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")

    match.title = data.title
    match.type = data.type
    match.description = data.description
    match.short_description = data.short_description
    match.story = data.story
    match.briefing = data.briefing
    match.objectives = data.objectives
    match.specific_rules = data.specific_rules
    match.phases = data.phases
    match.documents = data.documents
    match.date = data.date
    match.start_time = data.start_time
    match.field_open_time = data.field_open_time
    match.chrono_start_time = data.chrono_start_time
    match.briefing_time = data.briefing_time
    match.expected_end_time = data.expected_end_time
    match.capacity = data.capacity
    match.price = (
        data.price
        if data.price is not None
        else Decimal("10.00" if data.type == "STANDARD" else "15.00")
    )
    match.status = data.status
    match.registration_deadline = data.registration_deadline or datetime.combine(
        data.date - timedelta(days=1), time(22, 0)
    )
    match.cancellation_deadline = data.cancellation_deadline or datetime.combine(
        data.date - timedelta(days=1), data.start_time
    )

    await session.execute(delete(MatchGameMode).where(MatchGameMode.match_id == match.id))
    await session.execute(delete(MatchRoleQuota).where(MatchRoleQuota.match_id == match.id))
    session.add_all(
        [
            MatchGameMode(match_id=match.id, game_mode_id=mode_id, order=index + 1)
            for index, mode_id in enumerate(data.game_mode_ids[:3])
        ]
    )
    teams = (await session.scalars(select(Team))).all()
    role_limits = (
        ("APOYO", data.support_limit),
        ("DMR", data.dmr_limit),
        ("SNIPER", data.sniper_limit),
    )
    for team in teams:
        for role, limit in role_limits:
            session.add(MatchRoleQuota(match_id=match.id, team_id=team.id, role=role, limit=limit))
    session.add(
        AuditLog(
            actor_id=actor.id,
            action="MATCH_UPDATED",
            detail=f"Actualizó la configuración de {match.title}",
        )
    )
    await session.commit()
    return await match_payload(session, match)


@router.post(
    "/admin/matches/{match_id}/duplicate", status_code=status.HTTP_201_CREATED, tags=["admin"]
)
async def admin_duplicate_match(
    match_id: int, actor: OrganizerUser, session: Session
) -> dict[str, Any]:
    source = await session.get(Match, match_id)
    if source is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    modes = list(
        (
            await session.scalars(
                select(MatchGameMode.game_mode_id)
                .where(MatchGameMode.match_id == source.id)
                .order_by(MatchGameMode.order)
            )
        ).all()
    )
    new_date = source.date + timedelta(days=14)
    source_role_limits = {
        role: limit
        for role, limit in (
            await session.execute(
                select(MatchRoleQuota.role, MatchRoleQuota.limit)
                .where(MatchRoleQuota.match_id == source.id)
                .order_by(MatchRoleQuota.team_id)
            )
        ).all()
    }
    data = MatchInput(
        title=f"{source.title} — copia",
        type=cast(Literal["STANDARD", "SCRIPTED"], source.type),
        date=new_date,
        field_open_time=source.field_open_time,
        chrono_start_time=source.chrono_start_time,
        briefing_time=source.briefing_time,
        start_time=source.start_time,
        expected_end_time=source.expected_end_time,
        capacity=source.capacity,
        price=source.price,
        description=source.description,
        short_description=source.short_description,
        story=source.story,
        briefing=source.briefing,
        objectives=source.objectives,
        specific_rules=source.specific_rules,
        phases=source.phases,
        documents=source.documents,
        game_mode_ids=modes,
        support_limit=source_role_limits.get("APOYO", 2),
        dmr_limit=source_role_limits.get("DMR", 2),
        sniper_limit=source_role_limits.get("SNIPER", 1),
        status="DRAFT",
    )
    match = await create_match_record(session, data)
    session.add(
        AuditLog(
            actor_id=actor.id,
            action="MATCH_DUPLICATED",
            detail=f"Duplicó {source.title} como {match.title}",
        )
    )
    await session.commit()
    await session.refresh(match)
    return await match_payload(session, match)


@router.patch("/admin/matches/{match_id}/status", tags=["admin"])
async def admin_match_status(
    match_id: int, data: MatchStatusInput, actor: OrganizerUser, session: Session
) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    if match is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    previous = match.status
    match.status = data.status
    session.add(
        AuditLog(
            actor_id=actor.id,
            action="MATCH_STATUS",
            detail=f"Estado de {match.title}: {previous} → {data.status}",
        )
    )
    await session.commit()
    return await match_payload(session, match)


@router.get("/admin/matches/{match_id}/checkin", tags=["admin", "checkin"])
async def checkin_list(
    match_id: int,
    _: OrganizerUser,
    session: Session,
    search: str | None = Query(default=None, max_length=100),
) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    if match is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    query = (
        select(Registration)
        .join(User, User.id == Registration.user_id)
        .where(Registration.match_id == match.id)
    )
    if search:
        term = f"%{search.lower()}%"
        query = query.where(
            or_(
                func.lower(User.alias).like(term),
                func.lower(User.first_name + " " + User.last_name).like(term),
                func.lower(User.phone).like(term),
            )
        )
    rows = (await session.scalars(query.order_by(User.alias))).all()
    return {
        "match": await match_payload(session, match),
        "stats": await checkin_stats(session, match.id),
        "registrations": [await registration_payload(session, row, admin=True) for row in rows],
    }


@router.patch("/admin/checkin/{registration_id}", tags=["admin", "checkin"])
async def update_checkin(
    registration_id: int, data: CheckinUpdate, actor: OrganizerUser, session: Session
) -> dict[str, Any]:
    registration = await session.get(Registration, registration_id)
    if registration is None:
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
    changes: list[str] = []
    if data.attendance_status and data.attendance_status != registration.status:
        previous = registration.status
        registration.status = data.attendance_status
        registration.checked_in_at = datetime.now() if data.attendance_status == "PRESENT" else None
        registration.checked_in_by = actor.id if data.attendance_status == "PRESENT" else None
        changes.append(f"asistencia {previous} → {data.attendance_status}")
        if data.attendance_status in {"NO_SHOW", "LATE_CANCELLATION"}:
            existing = await session.scalar(
                select(AttendanceIncident).where(
                    AttendanceIncident.user_id == registration.user_id,
                    AttendanceIncident.match_id == registration.match_id,
                    AttendanceIncident.type == data.attendance_status,
                )
            )
            if existing is None:
                session.add(
                    AttendanceIncident(
                        user_id=registration.user_id,
                        match_id=registration.match_id,
                        type=data.attendance_status,
                        notes="Registrado desde Control de partida.",
                    )
                )
    if data.payment_status and data.payment_status != registration.payment_status:
        previous = registration.payment_status
        registration.payment_status = data.payment_status
        registration.paid_at = datetime.now() if data.payment_status == "PAID_CASH" else None
        registration.marked_paid_by = actor.id if data.payment_status == "PAID_CASH" else None
        changes.append(f"pago {previous} → {data.payment_status}")
    if data.rental_status and data.rental_status != registration.rental_status:
        previous = registration.rental_status
        registration.rental_status = data.rental_status
        if data.rental_status == "DELIVERED":
            registration.rental_delivered_at = utcnow()
            registration.rental_delivered_by = actor.id
        elif data.rental_status in {"PENDING", "APPROVED", "VALIDATED"}:
            registration.rental_delivered_at = None
            registration.rental_delivered_by = None
        changes.append(f"alquiler {previous} → {data.rental_status}")
    if data.notes is not None:
        registration.notes = data.notes
        changes.append("observaciones actualizadas")
    if changes:
        session.add(
            AuditLog(
                actor_id=actor.id,
                registration_id=registration.id,
                action="CHECKIN_UPDATE",
                detail=", ".join(changes),
            )
        )
    await session.commit()
    return {
        "registration": await registration_payload(session, registration, admin=True),
        "stats": await checkin_stats(session, registration.match_id),
    }


@router.patch("/admin/rentals/{rental_id}", tags=["admin", "rentals"])
async def validate_rental(
    rental_id: int, data: RentalValidationInput, actor: OrganizerUser, session: Session
) -> dict[str, Any]:
    rental = await session.get(RentalRequest, rental_id)
    if rental is None:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")
    rental.status = data.status
    registration = await session.get(Registration, rental.registration_id)
    if registration:
        registration.rental_status = (
            "APPROVED" if data.status in {"VALIDATED", "APPROVED"} else "PENDING"
        )
        session.add(
            AuditLog(
                actor_id=actor.id,
                registration_id=registration.id,
                action="RENTAL_VALIDATION",
                detail=f"Solicitud de alquiler → {data.status}",
            )
        )
    await session.commit()
    return {"id": rental.id, "status": rental.status}


@router.get("/admin/users", tags=["admin", "users"])
async def admin_users(
    _: OrganizerUser, session: Session, search: str | None = Query(default=None, max_length=100)
) -> list[dict[str, Any]]:
    query = select(User).where(User.role == "PLAYER")
    if search:
        term = f"%{search.lower()}%"
        query = query.where(
            or_(
                func.lower(User.alias).like(term),
                func.lower(User.first_name + " " + User.last_name).like(term),
            )
        )
    users = (await session.scalars(query.order_by(User.alias).limit(100))).all()
    result = []
    for user in users:
        incidents = (
            await session.scalar(
                select(func.count(AttendanceIncident.id)).where(
                    AttendanceIncident.user_id == user.id
                )
            )
            or 0
        )
        replicas = (
            await session.scalar(select(func.count(Replica.id)).where(Replica.user_id == user.id))
            or 0
        )
        registrations = (
            await session.scalar(
                select(func.count(Registration.id)).where(Registration.user_id == user.id)
            )
            or 0
        )
        result.append(
            {
                **user_payload(user, private=False),
                "incidents": incidents,
                "replicas": replicas,
                "registrations": registrations,
            }
        )
    return result
