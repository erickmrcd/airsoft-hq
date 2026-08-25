"""Add structured field location and public player registration data.

Revision ID: 20260825_0002
Revises: 20260825_0001
Create Date: 2026-08-25
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260825_0002"
down_revision: str | None = "20260825_0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

MAPS_URL = "https://www.google.com/maps/place/37882+Terradillos,+Salamanca/@40.8550027,-5.555034,340m/data=!3m1!1e3!4m6!3m5!1s0xd3f3d428fda70d3:0xfec8f1975f2f9c0a!8m2!3d40.8378518!4d-5.541386"


def _columns(table: str) -> set[str]:
    return {column["name"] for column in sa.inspect(op.get_bind()).get_columns(table)}


def _indexes(table: str) -> set[str]:
    return {index["name"] for index in sa.inspect(op.get_bind()).get_indexes(table)}


def upgrade() -> None:
    field_columns = _columns("game_fields")
    additions = {
        "slug": sa.Column("slug", sa.String(120), nullable=True),
        "locality": sa.Column("locality", sa.String(120), nullable=True),
        "province": sa.Column("province", sa.String(120), nullable=True),
        "postal_code": sa.Column("postal_code", sa.String(12), nullable=True),
        "latitude": sa.Column("latitude", sa.Numeric(10, 7), nullable=True),
        "longitude": sa.Column("longitude", sa.Numeric(10, 7), nullable=True),
        "google_maps_url": sa.Column("google_maps_url", sa.String(1000), nullable=True),
        "image_url": sa.Column("image_url", sa.String(500), nullable=True),
        "active": sa.Column("active", sa.Boolean(), nullable=True, server_default=sa.true()),
    }
    for name, column in additions.items():
        if name not in field_columns:
            op.add_column("game_fields", column)
    op.execute(
        sa.text(
            """UPDATE game_fields SET slug = 'terradillos-2', locality = 'Terradillos',
            province = 'Salamanca', postal_code = '37882', latitude = 40.8378518,
            longitude = -5.541386, google_maps_url = :maps, image_url = '/images/hero-squad.png',
            active = true, location = 'Terradillos, Salamanca — 37882',
            coordinates = '40.8378518, -5.541386', external_location_url = :maps
            WHERE name = 'Terradillos 2.0'"""
        ).bindparams(maps=MAPS_URL)
    )
    if "ix_game_fields_slug" not in _indexes("game_fields"):
        op.create_index("ix_game_fields_slug", "game_fields", ["slug"], unique=True)
    if "ix_game_fields_active" not in _indexes("game_fields"):
        op.create_index("ix_game_fields_active", "game_fields", ["active"])

    user_columns = _columns("users")
    user_additions = {
        "callsign": sa.Column("callsign", sa.String(80), nullable=True),
        "marketing_consent": sa.Column(
            "marketing_consent", sa.Boolean(), nullable=True, server_default=sa.false()
        ),
        "privacy_accepted_at": sa.Column("privacy_accepted_at", sa.DateTime(), nullable=True),
        "is_active": sa.Column("is_active", sa.Boolean(), nullable=True, server_default=sa.true()),
        "email_verified": sa.Column(
            "email_verified", sa.Boolean(), nullable=True, server_default=sa.false()
        ),
        "updated_at": sa.Column("updated_at", sa.DateTime(), nullable=True),
    }
    for name, column in user_additions.items():
        if name not in user_columns:
            op.add_column("users", column)
    op.execute(
        """UPDATE users SET callsign = alias, marketing_consent = false,
        privacy_accepted_at = created_at, is_active = true, email_verified = true,
        updated_at = created_at WHERE callsign IS NULL"""
    )
    indexes = _indexes("users")
    if "ix_users_callsign" not in indexes:
        op.create_index("ix_users_callsign", "users", ["callsign"])
    if "ix_users_is_active" not in indexes:
        op.create_index("ix_users_is_active", "users", ["is_active"])
    if "ux_users_callsign_lower" not in indexes:
        op.create_index(
            "ux_users_callsign_lower",
            "users",
            [sa.text("lower(callsign)")],
            unique=True,
        )


def downgrade() -> None:
    user_columns = _columns("users")
    for index in ("ux_users_callsign_lower", "ix_users_is_active", "ix_users_callsign"):
        if index in _indexes("users"):
            op.drop_index(index, table_name="users")
    for name in (
        "updated_at",
        "email_verified",
        "is_active",
        "privacy_accepted_at",
        "marketing_consent",
        "callsign",
    ):
        if name in user_columns:
            op.drop_column("users", name)
    field_columns = _columns("game_fields")
    for index in ("ix_game_fields_active", "ix_game_fields_slug"):
        if index in _indexes("game_fields"):
            op.drop_index(index, table_name="game_fields")
    for name in (
        "active",
        "image_url",
        "google_maps_url",
        "longitude",
        "latitude",
        "postal_code",
        "province",
        "locality",
        "slug",
    ):
        if name in field_columns:
            op.drop_column("game_fields", name)
