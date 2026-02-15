"""Initial migration

Revision ID: 001_initial
Revises: 
Create Date: 2026-02-15 10:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
import sqlmodel
import uuid

# revision identifiers
revision: str = '001_initial'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create users table
    op.create_table('user',
        sa.Column('id', sqlmodel.sql.sqltypes.GUID(), default=uuid.uuid4, nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('password_hash', sa.String(), nullable=False),
        sa.Column('first_name', sa.String(), nullable=True),
        sa.Column('last_name', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('email_verified', sa.Boolean(), nullable=False, default=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )

    # Create todos table
    op.create_table('todo',
        sa.Column('id', sqlmodel.sql.sqltypes.GUID(), default=uuid.uuid4, nullable=False),
        sa.Column('title', sa.String(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('status', sa.Enum('pending', 'in_progress', 'completed', name='todostatus'), nullable=False, default='pending'),
        sa.Column('priority', sa.Enum('low', 'medium', 'high', name='todopriority'), nullable=False, default='medium'),
        sa.Column('due_date', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.Column('owner_id', sqlmodel.sql.sqltypes.GUID(), nullable=False),
        sa.ForeignKeyConstraint(['owner_id'], ['user.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Create indexes
    op.create_index(op.f('ix_user_email'), 'user', ['email'], unique=True)
    op.create_index(op.f('ix_user_created_at'), 'user', ['created_at'], unique=False)
    op.create_index(op.f('ix_todo_owner_id'), 'todo', ['owner_id'], unique=False)
    op.create_index(op.f('ix_todo_status'), 'todo', ['status'], unique=False)
    op.create_index(op.f('ix_todo_due_date'), 'todo', ['due_date'], unique=False)
    op.create_index('ix_todo_owner_id_status', 'todo', ['owner_id', 'status'], unique=False)


def downgrade() -> None:
    # Drop indexes
    op.drop_index('ix_todo_owner_id_status', table_name='todo')
    op.drop_index(op.f('ix_todo_due_date'), table_name='todo')
    op.drop_index(op.f('ix_todo_status'), table_name='todo')
    op.drop_index(op.f('ix_todo_owner_id'), table_name='todo')
    op.drop_index(op.f('ix_user_created_at'), table_name='user')
    op.drop_index(op.f('ix_user_email'), table_name='user')

    # Drop tables
    op.drop_table('todo')
    op.drop_table('user')
    
    # Drop enums
    op.execute("DROP TYPE IF EXISTS todostatus")
    op.execute("DROP TYPE IF EXISTS todopriority")