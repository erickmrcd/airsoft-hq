"""Add community, field operations and improvement-loop capabilities.

Revision ID: 20260825_0003
Revises: 20260825_0002
Create Date: 2026-08-25
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

from app.core.database import Base
from app.modules.platform import models as platform_models  # noqa: F401

revision: str = "20260825_0003"
down_revision: str | None = "20260825_0002"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def _columns(table: str) -> set[str]:
    return {column["name"] for column in sa.inspect(op.get_bind()).get_columns(table)}


def _indexes(table: str) -> set[str]:
    return {index["name"] for index in sa.inspect(op.get_bind()).get_indexes(table)}


def _add_missing(table: str, additions: dict[str, sa.Column[object]]) -> None:
    columns = _columns(table)
    for name, column in additions.items():
        if name not in columns:
            op.add_column(table, column)


def upgrade() -> None:
    # The initial migration already follows this repository's metadata-backed strategy.
    # create_all only creates the new tables; the existing tables are extended below.
    Base.metadata.create_all(bind=op.get_bind())

    _add_missing(
        "users",
        {
            "first_game": sa.Column("first_game", sa.Boolean(), nullable=True),
            "onboarding_completed_at": sa.Column(
                "onboarding_completed_at", sa.DateTime(), nullable=True
            ),
        },
    )
    _add_missing(
        "camouflages",
        {
            "side": sa.Column("side", sa.String(30), nullable=True, server_default="BOSCOSO"),
            "active": sa.Column("active", sa.Boolean(), nullable=True, server_default=sa.true()),
        },
    )
    if "ix_camouflages_side" not in _indexes("camouflages"):
        op.create_index("ix_camouflages_side", "camouflages", ["side"])
    if "ix_camouflages_active" not in _indexes("camouflages"):
        op.create_index("ix_camouflages_active", "camouflages", ["active"])

    _add_missing(
        "matches",
        {
            "field_open_time": sa.Column(
                "field_open_time", sa.Time(), nullable=True, server_default="08:30:00"
            ),
            "chrono_start_time": sa.Column(
                "chrono_start_time", sa.Time(), nullable=True, server_default="09:15:00"
            ),
            "briefing_time": sa.Column(
                "briefing_time", sa.Time(), nullable=True, server_default="09:45:00"
            ),
            "phases": sa.Column("phases", sa.Text(), nullable=True, server_default=""),
            "documents": sa.Column("documents", sa.Text(), nullable=True, server_default=""),
            "aar_summary": sa.Column("aar_summary", sa.Text(), nullable=True),
            "aar_result": sa.Column("aar_result", sa.Text(), nullable=True),
            "aar_published": sa.Column(
                "aar_published", sa.Boolean(), nullable=True, server_default=sa.false()
            ),
        },
    )
    if "ix_matches_aar_published" not in _indexes("matches"):
        op.create_index("ix_matches_aar_published", "matches", ["aar_published"])

    _add_missing(
        "rental_platforms",
        {
            "contents": sa.Column("contents", sa.Text(), nullable=True, server_default=""),
            "configuration_complete": sa.Column(
                "configuration_complete", sa.Boolean(), nullable=True, server_default=sa.false()
            ),
        },
    )
    _add_missing(
        "registrations",
        {
            "squad_id": sa.Column(
                "squad_id", sa.Integer(), sa.ForeignKey("squads.id"), nullable=True
            ),
            "checked_in_by": sa.Column(
                "checked_in_by", sa.Integer(), sa.ForeignKey("users.id"), nullable=True
            ),
            "rental_delivered_at": sa.Column("rental_delivered_at", sa.DateTime(), nullable=True),
            "rental_delivered_by": sa.Column(
                "rental_delivered_by", sa.Integer(), sa.ForeignKey("users.id"), nullable=True
            ),
        },
    )
    if "ix_registrations_squad_id" not in _indexes("registrations"):
        op.create_index("ix_registrations_squad_id", "registrations", ["squad_id"])

    op.execute("UPDATE teams SET name = 'Bando Boscoso', slug = 'boscoso' WHERE slug = 'rojo'")
    op.execute("UPDATE teams SET name = 'Bando Árido', slug = 'arido' WHERE slug = 'arido'")
    op.execute(
        """UPDATE camouflages SET side = CASE
        WHEN recommended_team_id = (SELECT id FROM teams WHERE slug = 'boscoso') THEN 'BOSCOSO'
        ELSE 'ARIDO' END, active = true"""
    )
    op.execute("UPDATE rental_requests SET status = 'APPROVED' WHERE status = 'VALIDATED'")
    op.execute(
        "UPDATE registrations SET rental_status = 'APPROVED' WHERE rental_status = 'VALIDATED'"
    )


def downgrade() -> None:
    for table in (
        "demo_notifications",
        "galleries",
        "match_feedback",
        "briefing_acknowledgements",
        "chrono_checks",
        "match_objectives",
        "waitlist_entries",
    ):
        if sa.inspect(op.get_bind()).has_table(table):
            Base.metadata.tables[table].drop(bind=op.get_bind(), checkfirst=True)

    if "ix_registrations_squad_id" in _indexes("registrations"):
        op.drop_index("ix_registrations_squad_id", table_name="registrations")
    for name in ("rental_delivered_by", "rental_delivered_at", "checked_in_by", "squad_id"):
        if name in _columns("registrations"):
            op.drop_column("registrations", name)
    for name in ("configuration_complete", "contents"):
        if name in _columns("rental_platforms"):
            op.drop_column("rental_platforms", name)
    if "ix_matches_aar_published" in _indexes("matches"):
        op.drop_index("ix_matches_aar_published", table_name="matches")
    for name in (
        "aar_published",
        "aar_result",
        "aar_summary",
        "documents",
        "phases",
        "briefing_time",
        "chrono_start_time",
        "field_open_time",
    ):
        if name in _columns("matches"):
            op.drop_column("matches", name)
    for index in ("ix_camouflages_active", "ix_camouflages_side"):
        if index in _indexes("camouflages"):
            op.drop_index(index, table_name="camouflages")
    for name in ("active", "side"):
        if name in _columns("camouflages"):
            op.drop_column("camouflages", name)
    for name in ("onboarding_completed_at", "first_game"):
        if name in _columns("users"):
            op.drop_column("users", name)
    for table in ("squads", "role_rules"):
        if sa.inspect(op.get_bind()).has_table(table):
            Base.metadata.tables[table].drop(bind=op.get_bind(), checkfirst=True)
