"""add url and parent dataset to datasets

Revision ID: 7b67735ee9ab
Revises: f78aa6209697
Create Date: 2026-11-24 14:03:46.992122

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

from p2f_api.data.datasets import datasets

# revision identifiers, used by Alembic.
revision: str = '7b67735ee9ab'
down_revision: Union[str, Sequence[str], None] = 'f78aa6209697'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

url_c_name = "url"
parent_dataset_id_c_name = "parent_dataset_id"

def upgrade() -> None:
    """Upgrade schema."""
    # Add the url column
    op.add_column(table_name=datasets.__tablename__,
                  column=sa.Column(url_c_name, sa.Text, nullable=True))
    # Add the parent dataset column
    op.add_column(table_name=datasets.__tablename__,
                  column=sa.Column(parent_dataset_id_c_name, sa.Uuid, nullable=True, default=None))
    # Alter column DOI to allow for NULL
    op.alter_column(table_name=datasets.__tablename__,
                    column_name="doi", nullable=True)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column(table_name=datasets.__tablename__, column_name=url_c_name)
    op.drop_column(table_name=datasets.__tablename__, column_name=parent_dataset_id_c_name)