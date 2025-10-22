"""initial_schema

Revision ID: e521ecdb6553
Revises:
Create Date: 2025-10-22

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e521ecdb6553'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create alpha_status table
    op.create_table(
        'alpha_status',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('service_name', sa.String(length=100), nullable=False, server_default='bot_alphas'),
        sa.Column('is_healthy', sa.Boolean(), nullable=False, server_default='true'),
        sa.Column('last_health_check', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_alpha_status_id'), 'alpha_status', ['id'], unique=False)

    # Insert singleton record
    op.execute("INSERT INTO alpha_status (service_name) VALUES ('bot_alphas')")

    # Create alpha_config table
    op.create_table(
        'alpha_config',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('config_key', sa.String(length=100), nullable=False),
        sa.Column('config_value', sa.Text(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_alpha_config_id'), 'alpha_config', ['id'], unique=False)
    op.create_index(op.f('ix_alpha_config_config_key'), 'alpha_config', ['config_key'], unique=True)


def downgrade() -> None:
    op.drop_index(op.f('ix_alpha_config_config_key'), table_name='alpha_config')
    op.drop_index(op.f('ix_alpha_config_id'), table_name='alpha_config')
    op.drop_table('alpha_config')
    op.drop_index(op.f('ix_alpha_status_id'), table_name='alpha_status')
    op.drop_table('alpha_status')
