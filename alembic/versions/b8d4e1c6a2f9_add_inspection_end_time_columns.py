"""Add inspection end time columns

Revision ID: b8d4e1c6a2f9
Revises: f4a6c2b9d1e0
Create Date: 2026-11-30 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b8d4e1c6a2f9'
down_revision = 'f4a6c2b9d1e0'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        'inspection_assignments',
        sa.Column('first_inspection_end_time', sa.DateTime(), nullable=True, comment='第一次验收结束时间')
    )
    op.add_column(
        'inspection_assignments',
        sa.Column('second_inspection_end_time', sa.DateTime(), nullable=True, comment='第二次验收结束时间')
    )


def downgrade() -> None:
    op.drop_column('inspection_assignments', 'second_inspection_end_time')
    op.drop_column('inspection_assignments', 'first_inspection_end_time')
