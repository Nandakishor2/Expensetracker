"""add lending to enum_expense_category

Revision ID: 65a295ef9efa
Revises: fe418353afd7
Create Date: 2026-12-04 02:11:44.207339

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '65a295ef9efa'
down_revision: Union[str, Sequence[str], None] = 'fe418353afd7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute(
        "ALTER TYPE enum_expense_category ADD VALUE IF NOT EXISTS 'LENDING'"
    )


def downgrade() -> None:
    """Downgrade schema."""
    # PostgreSQL does not support removing individual values from an ENUM type directly.
    pass
