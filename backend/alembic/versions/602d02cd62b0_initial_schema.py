"""initial_schema

Revision ID: 602d02cd62b0
Revises:
Create Date: 2025-10-22

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '602d02cd62b0'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create bot_status table
    op.create_table(
        'bot_status',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='false'),
        sa.Column('last_toggled_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_bot_status_id'), 'bot_status', ['id'], unique=False)

    # Insert singleton record
    op.execute("INSERT INTO bot_status (is_active) VALUES (false)")

    # Create system_log table
    op.create_table(
        'system_log',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('level', sa.String(length=20), nullable=False),
        sa.Column('message', sa.Text(), nullable=False),
        sa.Column('service', sa.String(length=50), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_system_log_id'), 'system_log', ['id'], unique=False)
    op.create_index(op.f('ix_system_log_created_at'), 'system_log', ['created_at'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_system_log_created_at'), table_name='system_log')
    op.drop_index(op.f('ix_system_log_id'), table_name='system_log')
    op.drop_table('system_log')
    op.drop_index(op.f('ix_bot_status_id'), table_name='bot_status')
    op.drop_table('bot_status')
