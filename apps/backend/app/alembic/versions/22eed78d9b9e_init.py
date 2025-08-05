"""init

Revision ID: 22eed78d9b9e
Revises: d1d387343a2f
Create Date: 2025-08-05 16:48:46.579817

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '22eed78d9b9e'
down_revision: Union[str, Sequence[str], None] = 'd1d387343a2f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
