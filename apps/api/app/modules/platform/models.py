from __future__ import annotations

from datetime import UTC, date, datetime, time
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    Time,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


def utcnow() -> datetime:
    """Return a UTC value compatible with the database's naive DateTime columns."""
    return datetime.now(UTC).replace(tzinfo=None)


class GameField(Base):
    __tablename__ = "game_fields"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    description: Mapped[str] = mapped_column(Text)
    locality: Mapped[str] = mapped_column(String(120))
    province: Mapped[str] = mapped_column(String(120))
    postal_code: Mapped[str] = mapped_column(String(12))
    latitude: Mapped[Decimal] = mapped_column(Numeric(10, 7))
    longitude: Mapped[Decimal] = mapped_column(Numeric(10, 7))
    google_maps_url: Mapped[str] = mapped_column(String(1000))
    image_url: Mapped[str | None] = mapped_column(String(500))
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    # Compatibility fields retained while older clients migrate to the structured location.
    location: Mapped[str] = mapped_column(String(255))
    coordinates: Mapped[str | None] = mapped_column(String(80))
    arrival_instructions: Mapped[str] = mapped_column(Text)
    specific_rules: Mapped[str] = mapped_column(Text)
    external_location_url: Mapped[str | None] = mapped_column(String(500))


class Team(Base):
    __tablename__ = "teams"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    slug: Mapped[str] = mapped_column(String(80), unique=True)
    description: Mapped[str] = mapped_column(Text)
    color: Mapped[str] = mapped_column(String(20))


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), default="PLAYER", index=True)
    alias: Mapped[str] = mapped_column(String(80), index=True)
    callsign: Mapped[str] = mapped_column(String(80), index=True)
    __table_args__ = (Index("ux_users_callsign_lower", func.lower(callsign), unique=True),)
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(160))
    phone: Mapped[str] = mapped_column(String(40))
    usual_team_id: Mapped[int | None] = mapped_column(ForeignKey("teams.id"))
    usual_camouflage_id: Mapped[int | None] = mapped_column(ForeignKey("camouflages.id"))
    avatar_url: Mapped[str | None] = mapped_column(String(500))
    games_played: Mapped[int] = mapped_column(Integer, default=0)
    marketing_consent: Mapped[bool] = mapped_column(Boolean, default=False)
    privacy_accepted_at: Mapped[datetime] = mapped_column(DateTime)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, index=True)
    email_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    first_game: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    onboarding_completed_at: Mapped[datetime | None] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, onupdate=utcnow)


class GameMode(Base):
    __tablename__ = "game_modes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    description: Mapped[str] = mapped_column(Text)
    rules: Mapped[str] = mapped_column(Text)
    active: Mapped[bool] = mapped_column(Boolean, default=True)


class Camouflage(Base):
    __tablename__ = "camouflages"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    family: Mapped[str] = mapped_column(String(30))
    side: Mapped[str] = mapped_column(String(30), default="BOSCOSO", index=True)
    recommended_team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    description: Mapped[str] = mapped_column(Text)
    image_url: Mapped[str | None] = mapped_column(String(500))
    active: Mapped[bool] = mapped_column(Boolean, default=True, index=True)


class Match(Base):
    __tablename__ = "matches"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(180))
    slug: Mapped[str] = mapped_column(String(190), unique=True, index=True)
    type: Mapped[str] = mapped_column(String(20), index=True)
    description: Mapped[str] = mapped_column(Text)
    short_description: Mapped[str] = mapped_column(String(300))
    story: Mapped[str | None] = mapped_column(Text)
    briefing: Mapped[str | None] = mapped_column(Text)
    objectives: Mapped[str | None] = mapped_column(Text)
    specific_rules: Mapped[str | None] = mapped_column(Text)
    game_field_id: Mapped[int] = mapped_column(ForeignKey("game_fields.id"))
    date: Mapped[date] = mapped_column(Date, index=True)
    start_time: Mapped[time] = mapped_column(Time)
    field_open_time: Mapped[time] = mapped_column(Time, default=time(8, 30))
    chrono_start_time: Mapped[time] = mapped_column(Time, default=time(9, 15))
    briefing_time: Mapped[time] = mapped_column(Time, default=time(9, 45))
    expected_end_time: Mapped[time] = mapped_column(Time)
    capacity: Mapped[int] = mapped_column(Integer)
    price: Mapped[Decimal] = mapped_column(Numeric(8, 2))
    status: Mapped[str] = mapped_column(String(30), index=True)
    cover_image: Mapped[str | None] = mapped_column(String(500))
    registration_deadline: Mapped[datetime] = mapped_column(DateTime)
    cancellation_deadline: Mapped[datetime] = mapped_column(DateTime)
    phases: Mapped[str] = mapped_column(Text, default="")
    documents: Mapped[str] = mapped_column(Text, default="")
    aar_summary: Mapped[str | None] = mapped_column(Text)
    aar_result: Mapped[str | None] = mapped_column(Text)
    aar_published: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class MatchGameMode(Base):
    __tablename__ = "match_game_modes"

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"))
    game_mode_id: Mapped[int] = mapped_column(ForeignKey("game_modes.id"))
    order: Mapped[int] = mapped_column(Integer)


class MatchRoleQuota(Base):
    __tablename__ = "match_role_quotas"

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"))
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    role: Mapped[str] = mapped_column(String(30))
    limit: Mapped[int] = mapped_column(Integer)


class Replica(Base):
    __tablename__ = "replicas"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    nickname: Mapped[str | None] = mapped_column(String(100))
    manufacturer: Mapped[str | None] = mapped_column(String(120))
    model: Mapped[str] = mapped_column(String(160))
    platform: Mapped[str] = mapped_column(String(100))
    replica_type: Mapped[str] = mapped_column(String(30))
    category: Mapped[str] = mapped_column(String(30))
    power_fps: Mapped[int | None] = mapped_column(Integer)
    power_joules: Mapped[Decimal | None] = mapped_column(Numeric(4, 2))
    primary: Mapped[bool] = mapped_column(Boolean, default=False)
    image_url: Mapped[str | None] = mapped_column(String(500))
    notes: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class RentalPlatform(Base):
    __tablename__ = "rental_platforms"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(140), unique=True)
    description: Mapped[str] = mapped_column(Text)
    image_url: Mapped[str | None] = mapped_column(String(500))
    units_available: Mapped[int] = mapped_column(Integer, default=1)
    status: Mapped[str] = mapped_column(String(30), default="AVAILABLE")
    notes: Mapped[str] = mapped_column(Text, default="")
    contents: Mapped[str] = mapped_column(Text, default="")
    configuration_complete: Mapped[bool] = mapped_column(Boolean, default=False)


class RoleRule(Base):
    __tablename__ = "role_rules"

    id: Mapped[int] = mapped_column(primary_key=True)
    role: Mapped[str] = mapped_column(String(30), unique=True, index=True)
    label: Mapped[str] = mapped_column(String(100))
    max_joules: Mapped[Decimal] = mapped_column(Numeric(4, 2))
    minimum_distance_m: Mapped[int] = mapped_column(Integer)
    fire_mode: Mapped[str] = mapped_column(String(80))
    secondary_required: Mapped[bool] = mapped_column(Boolean, default=False)
    optic_required: Mapped[bool] = mapped_column(Boolean, default=False)
    bipod_required: Mapped[bool] = mapped_column(Boolean, default=False)
    notes: Mapped[str] = mapped_column(Text, default="")
    active: Mapped[bool] = mapped_column(Boolean, default=True)


class Registration(Base):
    __tablename__ = "registrations"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id"), index=True)
    camouflage_id: Mapped[int] = mapped_column(ForeignKey("camouflages.id"))
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    role: Mapped[str] = mapped_column(String(30))
    replica_id: Mapped[int | None] = mapped_column(ForeignKey("replicas.id"))
    squad_id: Mapped[int | None] = mapped_column(ForeignKey("squads.id"), index=True)
    status: Mapped[str] = mapped_column(String(30), default="REGISTERED", index=True)
    payment_status: Mapped[str] = mapped_column(String(30), default="PENDING", index=True)
    rental_status: Mapped[str] = mapped_column(String(30), default="NO", index=True)
    checked_in_at: Mapped[datetime | None] = mapped_column(DateTime)
    checked_in_by: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    paid_at: Mapped[datetime | None] = mapped_column(DateTime)
    marked_paid_by: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    rental_delivered_at: Mapped[datetime | None] = mapped_column(DateTime)
    rental_delivered_by: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    notes: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class RentalRequest(Base):
    __tablename__ = "rental_requests"

    id: Mapped[int] = mapped_column(primary_key=True)
    registration_id: Mapped[int] = mapped_column(ForeignKey("registrations.id"), unique=True)
    platform_id: Mapped[int] = mapped_column(ForeignKey("rental_platforms.id"))
    birth_date: Mapped[date | None] = mapped_column(Date)
    notes: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(30), default="PENDING_VALIDATION")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class AttendanceIncident(Base):
    __tablename__ = "attendance_incidents"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id"))
    type: Mapped[str] = mapped_column(String(30))
    notes: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    actor_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    registration_id: Mapped[int | None] = mapped_column(ForeignKey("registrations.id"))
    action: Mapped[str] = mapped_column(String(80))
    detail: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class WaitlistEntry(Base):
    __tablename__ = "waitlist_entries"
    __table_args__ = (UniqueConstraint("user_id", "match_id", name="uq_waitlist_user_match"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id"), index=True)
    camouflage_id: Mapped[int] = mapped_column(ForeignKey("camouflages.id"))
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    role: Mapped[str] = mapped_column(String(30))
    replica_id: Mapped[int | None] = mapped_column(ForeignKey("replicas.id"))
    rental_needed: Mapped[bool] = mapped_column(Boolean, default=False)
    rental_platform_id: Mapped[int | None] = mapped_column(ForeignKey("rental_platforms.id"))
    rental_birth_date: Mapped[date | None] = mapped_column(Date)
    rental_notes: Mapped[str] = mapped_column(Text, default="")
    notes: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(30), default="WAITING", index=True)
    promoted_registration_id: Mapped[int | None] = mapped_column(ForeignKey("registrations.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    promoted_at: Mapped[datetime | None] = mapped_column(DateTime)


class Squad(Base):
    __tablename__ = "squads"
    __table_args__ = (
        UniqueConstraint("match_id", "side_id", "name", name="uq_squad_match_side_name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"), index=True)
    side_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    name: Mapped[str] = mapped_column(String(100))
    leader_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))


class MatchObjective(Base):
    __tablename__ = "match_objectives"

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"), index=True)
    squad_id: Mapped[int | None] = mapped_column(ForeignKey("squads.id"))
    side_id: Mapped[int | None] = mapped_column(ForeignKey("teams.id"))
    title: Mapped[str] = mapped_column(String(180))
    description: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(30), default="PENDING")
    order: Mapped[int] = mapped_column(Integer, default=1)
    visible_from: Mapped[datetime | None] = mapped_column(DateTime)


class ChronoCheck(Base):
    __tablename__ = "chrono_checks"

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id"), index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    replica_id: Mapped[int | None] = mapped_column(ForeignKey("replicas.id"))
    role: Mapped[str] = mapped_column(String(30))
    measured_joules: Mapped[Decimal] = mapped_column(Numeric(4, 2))
    measured_fps: Mapped[int | None] = mapped_column(Integer)
    bb_weight: Mapped[Decimal | None] = mapped_column(Numeric(4, 2))
    status: Mapped[str] = mapped_column(String(20), index=True)
    checked_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    checked_by: Mapped[int] = mapped_column(ForeignKey("users.id"))


class BriefingAcknowledgement(Base):
    __tablename__ = "briefing_acknowledgements"
    __table_args__ = (UniqueConstraint("match_id", "user_id", name="uq_briefing_match_user"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"), index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    read_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class MatchFeedback(Base):
    __tablename__ = "match_feedback"
    __table_args__ = (UniqueConstraint("match_id", "user_id", name="uq_feedback_match_user"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"), index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    rating: Mapped[int] = mapped_column(Integer)
    objectives_clear: Mapped[str] = mapped_column(String(20))
    balanced: Mapped[bool] = mapped_column(Boolean)
    organization: Mapped[str] = mapped_column(String(20))
    would_return: Mapped[bool] = mapped_column(Boolean)
    comment: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class Gallery(Base):
    __tablename__ = "galleries"

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(180))
    cover_image: Mapped[str | None] = mapped_column(String(500))
    external_url: Mapped[str] = mapped_column(String(1000))
    published: Mapped[bool] = mapped_column(Boolean, default=True)


class DemoNotification(Base):
    __tablename__ = "demo_notifications"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    kind: Mapped[str] = mapped_column(String(40))
    title: Mapped[str] = mapped_column(String(180))
    body: Mapped[str] = mapped_column(Text)
    read_at: Mapped[datetime | None] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
