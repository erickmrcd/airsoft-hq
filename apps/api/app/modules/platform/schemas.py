from datetime import date, datetime, time
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=255)
    password: str = Field(min_length=8, max_length=128)


class RegisterInput(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    callsign: str = Field(
        min_length=2,
        max_length=80,
        pattern=r"^[\wÀ-ÿ][\wÀ-ÿ _-]*$",
    )
    first_name: str = Field(min_length=2, max_length=100)
    last_name: str = Field(min_length=2, max_length=160)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=255)
    phone: str = Field(pattern=r"^\+?[0-9][0-9 ()-]{7,24}$", max_length=30)
    password: str = Field(min_length=8, max_length=128)
    privacy_accepted: Literal[True]
    marketing_consent: bool = False


class ProfileInput(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    callsign: str = Field(
        min_length=2,
        max_length=80,
        pattern=r"^[\wÀ-ÿ][\wÀ-ÿ _-]*$",
    )
    first_name: str = Field(min_length=2, max_length=100)
    last_name: str = Field(min_length=2, max_length=160)
    phone: str = Field(pattern=r"^\+?[0-9][0-9 ()-]{7,24}$", max_length=30)


class ForgotPasswordInput(BaseModel):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=255)


class ReplicaInput(BaseModel):
    nickname: str | None = Field(default=None, max_length=100)
    manufacturer: str | None = Field(default=None, max_length=120)
    model: str = Field(min_length=2, max_length=160)
    platform: str = Field(min_length=2, max_length=100)
    replica_type: Literal["AEG", "GBB", "HPA", "SPRING", "OTHER"]
    category: Literal["Fusil", "Subfusil", "Pistola", "Apoyo", "DMR", "Sniper", "Escopeta", "Otro"]
    power_fps: int | None = Field(default=None, ge=0, le=900)
    power_joules: Decimal | None = Field(default=None, ge=0, le=10)
    primary: bool = False
    image_url: str | None = None
    notes: str = Field(default="", max_length=1000)


class RegistrationInput(BaseModel):
    camouflage_id: int
    team_id: int | None = None
    role: Literal["FUSILERO", "APOYO", "DMR", "SNIPER"]
    replica_id: int | None = None
    rental_needed: bool = False
    rental_platform_id: int | None = None
    rental_birth_date: date | None = None
    rental_notes: str = Field(default="", max_length=1000)
    notes: str = Field(default="", max_length=1000)


class CheckinUpdate(BaseModel):
    attendance_status: (
        Literal["REGISTERED", "PRESENT", "NO_SHOW", "CANCELLED_ON_TIME", "LATE_CANCELLATION"] | None
    ) = None
    payment_status: Literal["PENDING", "PAID_CASH"] | None = None
    rental_status: Literal["NO", "PENDING", "VALIDATED", "DELIVERED", "RETURNED"] | None = None
    notes: str | None = Field(default=None, max_length=1000)


class MatchInput(BaseModel):
    title: str = Field(min_length=3, max_length=180)
    type: Literal["STANDARD", "SCRIPTED"] = "STANDARD"
    date: date
    start_time: time = time(9, 0)
    expected_end_time: time = time(14, 0)
    capacity: int = Field(default=60, ge=1, le=500)
    price: Decimal | None = Field(default=None, ge=0, le=500)
    description: str = Field(
        default="Jornada de airsoft organizada en Terradillos 2.0.", max_length=5000
    )
    short_description: str = Field(
        default="Tres modos, dos equipos y una mañana para disfrutar.", max_length=300
    )
    story: str | None = None
    briefing: str | None = None
    objectives: str | None = None
    specific_rules: str | None = None
    game_mode_ids: list[int] = Field(default_factory=list, max_length=3)
    cancellation_deadline: datetime | None = None
    registration_deadline: datetime | None = None
    support_limit: int = Field(default=2, ge=0, le=50)
    dmr_limit: int = Field(default=2, ge=0, le=50)
    sniper_limit: int = Field(default=1, ge=0, le=50)
    status: Literal["DRAFT", "PUBLISHED", "REGISTRATION_OPEN", "FULL", "FINISHED", "CANCELLED"] = (
        "DRAFT"
    )


class MatchStatusInput(BaseModel):
    status: Literal["DRAFT", "PUBLISHED", "REGISTRATION_OPEN", "FULL", "FINISHED", "CANCELLED"]


class RentalValidationInput(BaseModel):
    status: Literal["PENDING_VALIDATION", "VALIDATED", "REJECTED"]
