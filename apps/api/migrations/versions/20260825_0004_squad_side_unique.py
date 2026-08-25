"""Allow the same squad name once per side.

Revision ID: 20260825_0004
Revises: 20260825_0003
Create Date: 2026-08-25
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260825_0004"
down_revision: str | None = "20260825_0003"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def _constraints() -> set[str]:
    return {
        constraint["name"]
        for constraint in sa.inspect(op.get_bind()).get_unique_constraints("squads")
        if constraint["name"]
    }


def upgrade() -> None:
    constraints = _constraints()
    if "uq_squad_match_name" in constraints:
        op.drop_constraint("uq_squad_match_name", "squads", type_="unique")
    if "uq_squad_match_side_name" not in constraints:
        op.create_unique_constraint(
            "uq_squad_match_side_name", "squads", ["match_id", "side_id", "name"]
        )


def downgrade() -> None:
    constraints = _constraints()
    if "uq_squad_match_side_name" in constraints:
        op.drop_constraint("uq_squad_match_side_name", "squads", type_="unique")
    if "uq_squad_match_name" not in constraints:
        op.create_unique_constraint("uq_squad_match_name", "squads", ["match_id", "name"])
