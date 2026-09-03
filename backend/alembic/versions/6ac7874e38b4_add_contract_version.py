"""add contract version

Revision ID: 6ac7874e38b4
Revises: f804955e8367
Create Date: 2026-09-03 09:31:08.219956

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6ac7874e38b4'
down_revision: Union[str, Sequence[str], None] = 'f804955e8367'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Add the version column temporarily as nullable
    op.add_column(
        'contracts',
        sa.Column('version', sa.Integer(), nullable=True)
    )

    # Set existing contracts to version 1
    op.execute(
        'UPDATE contracts SET version = 1 WHERE version IS NULL'
    )

    # Make the column NOT NULL
    op.alter_column(
        'contracts',
        'version',
        existing_type=sa.Integer(),
        nullable=False
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('contracts', 'version')