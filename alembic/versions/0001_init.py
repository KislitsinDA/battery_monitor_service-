
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
import uuid

# revision identifiers, used by Alembic.
revision = '0001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table('devices',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False, unique=True),
        sa.Column('firmware_version', sa.String(length=50), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )
    op.create_table('batteries',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False, unique=True),
        sa.Column('nominal_voltage', sa.Numeric(5,2), nullable=False),
        sa.Column('remaining_capacity_pct', sa.Integer(), nullable=False),
        sa.Column('service_life_months', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )
    op.create_table('device_batteries',
        sa.Column('device_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('devices.id', ondelete="CASCADE"), primary_key=True, nullable=False),
        sa.Column('battery_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('batteries.id', ondelete="CASCADE"), primary_key=True, nullable=False),
        sa.UniqueConstraint('device_id', 'battery_id', name='uq_device_battery'),
    )

def downgrade():
    op.drop_table('device_batteries')
    op.drop_table('batteries')
    op.drop_table('devices')
