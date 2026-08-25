from __future__ import annotations

from datetime import date, timedelta
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlalchemy import func, select

from app.modules.platform.models import (
    AuditLog,
    BriefingAcknowledgement,
    ChronoCheck,
    DemoNotification,
    Gallery,
    Match,
    MatchFeedback,
    MatchGameMode,
    MatchObjective,
    Registration,
    RoleRule,
    Squad,
    Team,
    User,
    utcnow,
)
from app.modules.platform.router import ACTIVE_REGISTRATION_STATES, registration_payload
from app.modules.platform.schemas import (
    AarInput,
    ChronoInput,
    FeedbackInput,
    GalleryInput,
    ObjectiveInput,
    ObjectiveStatusInput,
    SquadAssignmentInput,
    SquadInput,
)
from app.modules.platform.security import CurrentUser, OrganizerUser, Session

router = APIRouter(prefix="/api/v1")


def rule_payload(rule: RoleRule) -> dict[str, Any]:
    return {
        "id": rule.id,
        "role": rule.role,
        "label": rule.label,
        "max_joules": float(rule.max_joules),
        "minimum_distance_m": rule.minimum_distance_m,
        "fire_mode": rule.fire_mode,
        "secondary_required": rule.secondary_required,
        "optic_required": rule.optic_required,
        "bipod_required": rule.bipod_required,
        "notes": rule.notes,
    }


@router.get("/role-rules", tags=["rules"])
async def role_rules(session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(RoleRule).where(RoleRule.active.is_(True)).order_by(RoleRule.max_joules)
        )
    ).all()
    return [rule_payload(row) for row in rows]


@router.get("/equipment", tags=["equipment"])
async def equipment_guide() -> list[dict[str, Any]]:
    return [
        {
            "slug": "obligatorio",
            "title": "Obligatorio",
            "items": ["Gafas homologadas", "Pañuelo rojo", "Uniformidad", "Walkie"],
        },
        {
            "slug": "recomendado",
            "title": "Recomendado",
            "items": ["Botas adecuadas", "Protección facial", "Casco", "Secundaria si corresponde"],
        },
        {
            "slug": "replica",
            "title": "Réplica",
            "items": ["Baterías", "Cargadores", "BBs", "Accesorios útiles"],
        },
        {
            "slug": "nocturnas",
            "title": "Nocturnas",
            "items": ["Trazador o linterna", "Luz roja"],
        },
    ]


@router.get("/notifications/me", tags=["notifications"])
async def notifications(user: CurrentUser, session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(DemoNotification)
            .where(DemoNotification.user_id == user.id)
            .order_by(DemoNotification.created_at.desc())
            .limit(20)
        )
    ).all()
    return [
        {
            "id": row.id,
            "kind": row.kind,
            "title": row.title,
            "body": row.body,
            "read_at": row.read_at.isoformat() if row.read_at else None,
            "created_at": row.created_at.isoformat(),
        }
        for row in rows
    ]


@router.post("/registrations/{registration_id}/briefing/read", tags=["briefing"])
async def acknowledge_briefing(
    registration_id: int, user: CurrentUser, session: Session
) -> dict[str, Any]:
    registration = await session.get(Registration, registration_id)
    if registration is None or registration.user_id != user.id:
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
    match = await session.get(Match, registration.match_id)
    if match is None or match.type != "SCRIPTED":
        raise HTTPException(status_code=409, detail="Esta partida no tiene briefing personal")
    acknowledgement = await session.scalar(
        select(BriefingAcknowledgement).where(
            BriefingAcknowledgement.match_id == match.id,
            BriefingAcknowledgement.user_id == user.id,
        )
    )
    if acknowledgement is None:
        acknowledgement = BriefingAcknowledgement(match_id=match.id, user_id=user.id)
        session.add(acknowledgement)
    else:
        acknowledgement.read_at = utcnow()
    await session.commit()
    await session.refresh(acknowledgement)
    read_count = await session.scalar(
        select(func.count(BriefingAcknowledgement.id)).where(
            BriefingAcknowledgement.match_id == match.id
        )
    )
    registered = await session.scalar(
        select(func.count(Registration.id)).where(
            Registration.match_id == match.id,
            Registration.status.in_(ACTIVE_REGISTRATION_STATES),
        )
    )
    return {
        "read_at": acknowledgement.read_at.isoformat(),
        "read_count": read_count or 0,
        "registered": registered or 0,
    }


@router.post("/matches/{match_id}/feedback", tags=["feedback"])
async def submit_feedback(
    match_id: int, data: FeedbackInput, user: CurrentUser, session: Session
) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    registration = await session.scalar(
        select(Registration).where(
            Registration.match_id == match_id,
            Registration.user_id == user.id,
            Registration.status.in_(("PRESENT", "REGISTERED")),
        )
    )
    if match is None or match.status != "FINISHED" or registration is None:
        raise HTTPException(status_code=409, detail="El feedback se abre al terminar tu partida")
    feedback = await session.scalar(
        select(MatchFeedback).where(
            MatchFeedback.match_id == match_id, MatchFeedback.user_id == user.id
        )
    )
    if feedback is None:
        feedback = MatchFeedback(match_id=match_id, user_id=user.id, **data.model_dump())
        session.add(feedback)
    else:
        for key, value in data.model_dump().items():
            setattr(feedback, key, value)
    await session.commit()
    return {
        "id": feedback.id,
        "message": "Gracias. Tu opinión ayuda a mejorar la siguiente jornada.",
    }


@router.post("/admin/matches/{match_id}/chrono/{registration_id}", tags=["admin", "chrono"])
async def record_chrono(
    match_id: int,
    registration_id: int,
    data: ChronoInput,
    actor: OrganizerUser,
    session: Session,
) -> dict[str, Any]:
    registration = await session.get(Registration, registration_id)
    if registration is None or registration.match_id != match_id:
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
    rule = await session.scalar(select(RoleRule).where(RoleRule.role == registration.role))
    if rule is None:
        raise HTTPException(status_code=409, detail="No existe un límite configurado para este rol")
    check_status = data.status or ("PASS" if data.measured_joules <= rule.max_joules else "FAIL")
    check = ChronoCheck(
        match_id=match_id,
        user_id=registration.user_id,
        replica_id=registration.replica_id,
        role=registration.role,
        measured_joules=data.measured_joules,
        measured_fps=data.measured_fps,
        bb_weight=data.bb_weight,
        status=check_status,
        checked_by=actor.id,
    )
    session.add(check)
    await session.flush()
    session.add(
        AuditLog(
            actor_id=actor.id,
            registration_id=registration.id,
            action="CHRONO_CHECK",
            detail=(
                f"Crono {float(data.measured_joules):.2f} J · {registration.role} · {check_status}"
            ),
        )
    )
    await session.commit()
    await session.refresh(check)
    return {
        "id": check.id,
        "role": check.role,
        "measured_joules": float(check.measured_joules),
        "measured_fps": check.measured_fps,
        "bb_weight": float(check.bb_weight) if check.bb_weight is not None else None,
        "max_joules": float(rule.max_joules),
        "minimum_distance_m": rule.minimum_distance_m,
        "status": check.status,
        "checked_at": check.checked_at.isoformat(),
    }


@router.get("/matches/{match_id}/operations", tags=["matches", "objectives"])
async def match_operations(match_id: int, session: Session) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    if match is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    teams = {row.id: row for row in (await session.scalars(select(Team))).all()}
    squads = (
        await session.scalars(select(Squad).where(Squad.match_id == match_id).order_by(Squad.name))
    ).all()
    objectives = (
        await session.scalars(
            select(MatchObjective)
            .where(MatchObjective.match_id == match_id)
            .order_by(MatchObjective.order)
        )
    ).all()
    read_count = await session.scalar(
        select(func.count(BriefingAcknowledgement.id)).where(
            BriefingAcknowledgement.match_id == match_id
        )
    )
    registered = await session.scalar(
        select(func.count(Registration.id)).where(
            Registration.match_id == match_id,
            Registration.status.in_(ACTIVE_REGISTRATION_STATES),
        )
    )
    return {
        "squads": [
            {
                "id": row.id,
                "name": row.name,
                "side": {
                    "id": teams[row.side_id].id,
                    "name": teams[row.side_id].name,
                    "slug": teams[row.side_id].slug,
                },
                "leader_user_id": row.leader_user_id,
            }
            for row in squads
        ],
        "objectives": [
            {
                "id": row.id,
                "title": row.title,
                "description": row.description,
                "status": row.status,
                "order": row.order,
                "squad_id": row.squad_id,
                "side_id": row.side_id,
            }
            for row in objectives
        ],
        "briefing": {"read": read_count or 0, "registered": registered or 0},
    }


@router.post("/admin/matches/{match_id}/squads", tags=["admin", "squads"])
async def create_squad(
    match_id: int, data: SquadInput, _: OrganizerUser, session: Session
) -> dict[str, Any]:
    if await session.get(Match, match_id) is None or await session.get(Team, data.side_id) is None:
        raise HTTPException(status_code=422, detail="Partida o bando no válido")
    squad = Squad(match_id=match_id, **data.model_dump())
    session.add(squad)
    await session.commit()
    await session.refresh(squad)
    return {"id": squad.id, "name": squad.name, "side_id": squad.side_id}


@router.patch("/admin/registrations/{registration_id}/squad", tags=["admin", "squads"])
async def assign_squad(
    registration_id: int,
    data: SquadAssignmentInput,
    actor: OrganizerUser,
    session: Session,
) -> dict[str, Any]:
    registration = await session.get(Registration, registration_id)
    if registration is None:
        raise HTTPException(status_code=404, detail="Inscripción no encontrada")
    if data.squad_id:
        squad = await session.get(Squad, data.squad_id)
        if squad is None or squad.match_id != registration.match_id:
            raise HTTPException(status_code=422, detail="Escuadra no válida")
        registration.team_id = squad.side_id
    registration.squad_id = data.squad_id
    session.add(
        AuditLog(
            actor_id=actor.id,
            registration_id=registration.id,
            action="SQUAD_ASSIGNMENT",
            detail=f"Escuadra asignada: {data.squad_id or 'sin escuadra'}",
        )
    )
    await session.commit()
    return await registration_payload(session, registration, admin=True)


@router.post("/admin/matches/{match_id}/objectives", tags=["admin", "objectives"])
async def create_objective(
    match_id: int, data: ObjectiveInput, _: OrganizerUser, session: Session
) -> dict[str, Any]:
    if await session.get(Match, match_id) is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    objective = MatchObjective(match_id=match_id, **data.model_dump())
    session.add(objective)
    await session.commit()
    await session.refresh(objective)
    return {"id": objective.id, "title": objective.title, "status": objective.status}


@router.patch("/admin/objectives/{objective_id}", tags=["admin", "objectives"])
async def update_objective_status(
    objective_id: int, data: ObjectiveStatusInput, _: OrganizerUser, session: Session
) -> dict[str, Any]:
    objective = await session.get(MatchObjective, objective_id)
    if objective is None:
        raise HTTPException(status_code=404, detail="Objetivo no encontrado")
    objective.status = data.status
    await session.commit()
    return {"id": objective.id, "status": objective.status}


@router.get("/galleries", tags=["galleries"])
async def galleries(session: Session) -> list[dict[str, Any]]:
    rows = (
        await session.scalars(
            select(Gallery).where(Gallery.published.is_(True)).order_by(Gallery.id.desc())
        )
    ).all()
    result: list[dict[str, Any]] = []
    for row in rows:
        match = await session.get(Match, row.match_id)
        result.append(
            {
                "id": row.id,
                "title": row.title,
                "cover_image": row.cover_image,
                "external_url": row.external_url,
                "match": {
                    "title": match.title,
                    "slug": match.slug,
                    "date": match.date.isoformat(),
                }
                if match
                else None,
            }
        )
    return result


@router.post("/admin/matches/{match_id}/galleries", tags=["admin", "galleries"])
async def create_gallery(
    match_id: int, data: GalleryInput, _: OrganizerUser, session: Session
) -> dict[str, Any]:
    if await session.get(Match, match_id) is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    gallery = Gallery(match_id=match_id, **data.model_dump())
    session.add(gallery)
    await session.commit()
    await session.refresh(gallery)
    return {"id": gallery.id, "title": gallery.title}


@router.get("/matches/{slug}/aar", tags=["matches", "aar"])
async def aar(slug: str, session: Session) -> dict[str, Any]:
    match = await session.scalar(select(Match).where(Match.slug == slug))
    if match is None or not match.aar_published:
        raise HTTPException(status_code=404, detail="AAR no publicado")
    attendees = await session.scalar(
        select(func.count(Registration.id)).where(
            Registration.match_id == match.id, Registration.status == "PRESENT"
        )
    )
    mode_rows = (
        await session.execute(select(MatchGameMode.order).where(MatchGameMode.match_id == match.id))
    ).all()
    gallery_rows = (
        await session.scalars(
            select(Gallery).where(Gallery.match_id == match.id, Gallery.published.is_(True))
        )
    ).all()
    next_match = await session.scalar(
        select(Match)
        .where(
            Match.date > match.date,
            Match.status.in_(("PUBLISHED", "REGISTRATION_OPEN", "FULL")),
        )
        .order_by(Match.date)
    )
    return {
        "title": f"AAR — {match.title}",
        "match": {"title": match.title, "slug": match.slug, "date": match.date.isoformat()},
        "attendees": attendees or 0,
        "modes_count": len(mode_rows),
        "summary": match.aar_summary,
        "result": match.aar_result,
        "galleries": [
            {
                "id": row.id,
                "title": row.title,
                "cover_image": row.cover_image,
                "external_url": row.external_url,
            }
            for row in gallery_rows
        ],
        "next_match": {
            "title": next_match.title,
            "slug": next_match.slug,
            "date": next_match.date.isoformat(),
        }
        if next_match
        else None,
    }


@router.put("/admin/matches/{match_id}/aar", tags=["admin", "aar"])
async def publish_aar(
    match_id: int, data: AarInput, _: OrganizerUser, session: Session
) -> dict[str, Any]:
    match = await session.get(Match, match_id)
    if match is None:
        raise HTTPException(status_code=404, detail="Partida no encontrada")
    match.aar_summary = data.summary
    match.aar_result = data.result
    match.aar_published = data.published
    await session.commit()
    return {"match_id": match.id, "published": match.aar_published}


@router.get("/admin/insights", tags=["admin", "feedback"])
async def insights(_: OrganizerUser, session: Session) -> dict[str, Any]:
    players = await session.scalar(select(func.count(User.id)).where(User.role == "PLAYER")) or 0
    cutoff = date.today() - timedelta(days=90)
    active_players = (
        await session.scalar(
            select(func.count(func.distinct(Registration.user_id)))
            .join(Match, Match.id == Registration.match_id)
            .where(Match.date >= cutoff, Registration.status == "PRESENT")
        )
        or 0
    )
    new_players = (
        await session.scalar(
            select(func.count(User.id)).where(
                User.role == "PLAYER", User.created_at >= utcnow() - timedelta(days=90)
            )
        )
        or 0
    )
    recurrent = (
        await session.scalar(
            select(func.count(User.id)).where(User.role == "PLAYER", User.games_played >= 2)
        )
        or 0
    )
    finished = (
        await session.scalars(
            select(Match).where(Match.status == "FINISHED").order_by(Match.date.desc())
        )
    ).all()
    feedback_rows = (await session.scalars(select(MatchFeedback))).all()
    attendance_rates: list[float] = []
    for match in finished:
        total = await session.scalar(
            select(func.count(Registration.id)).where(Registration.match_id == match.id)
        )
        present = await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == match.id, Registration.status == "PRESENT"
            )
        )
        if total:
            attendance_rates.append((present or 0) / total * 100)
    rating = sum(row.rating for row in feedback_rows) / len(feedback_rows) if feedback_rows else 0
    return_rate = (
        sum(1 for row in feedback_rows if row.would_return) / len(feedback_rows) * 100
        if feedback_rows
        else 0
    )
    latest = finished[0] if finished else None
    latest_feedback = [row for row in feedback_rows if latest and row.match_id == latest.id]
    latest_total = (
        await session.scalar(
            select(func.count(Registration.id)).where(Registration.match_id == latest.id)
        )
        if latest
        else 0
    )
    latest_present = (
        await session.scalar(
            select(func.count(Registration.id)).where(
                Registration.match_id == latest.id, Registration.status == "PRESENT"
            )
        )
        if latest
        else 0
    )
    return {
        "community": {
            "registered_players": players,
            "active_players_90d": active_players,
            "new_players_90d": new_players,
            "recurrent_players": recurrent,
            "matches_played": len(finished),
            "average_attendance": round(sum(attendance_rates) / len(attendance_rates), 1)
            if attendance_rates
            else 0,
            "average_rating": round(rating, 1),
            "would_return_percentage": round(return_rate),
            "feedback_responses": len(feedback_rows),
        },
        "latest_match": {
            "id": latest.id,
            "title": latest.title,
            "attendees": latest_present or 0,
            "attendance_percentage": round((latest_present or 0) / (latest_total or 1) * 100),
            "average_rating": round(
                sum(row.rating for row in latest_feedback) / len(latest_feedback), 1
            )
            if latest_feedback
            else 0,
            "feedback_responses": len(latest_feedback),
            "would_return_percentage": round(
                sum(1 for row in latest_feedback if row.would_return)
                / (len(latest_feedback) or 1)
                * 100
            ),
            "objectives_clear_percentage": round(
                sum(1 for row in latest_feedback if row.objectives_clear == "YES")
                / (len(latest_feedback) or 1)
                * 100
            ),
            "comments": [row.comment for row in latest_feedback if row.comment][-6:],
        }
        if latest
        else None,
    }
