"""add p2f_api_metadata

Revision ID: f78aa6209697
Revises: 
Create Date: 2026-11-02 16:55:54.083622

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.orm import Session
from data.db_connection import engine


# revision identifiers, used by Alembic.
revision: str = 'f78aa6209697'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

p2f_api_metadata = "p2f_api_metadata"

def upgrade() -> None:
    op.create_table(
        p2f_api_metadata,
        sa.Column("pk_api_metadata", sa.BigInteger, primary_key=True),
        sa.Column("api_key", sa.String(127), nullable=False),
        sa.Column("api_value", sa.Text, nullable=True),
        sa.Column("creation_timestamp", sa.DateTime(timezone=True), default=sa.func.now()),
        sa.Column("update_timestamp", sa.DateTime(timezone=True), default=sa.func.now(), onupdate=sa.func.now())
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table(p2f_api_metadata)
