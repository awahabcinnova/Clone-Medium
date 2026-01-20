"""Add oauth_provider column to users table

Revision ID: 001
Revises: 
Create Date: 2025-12-12

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Add oauth_provider column to users table
    op.add_column('users', sa.Column(
        'oauth_provider', sa.String(50), nullable=True))


def downgrade() -> None:
    # Remove oauth_provider column from users table
    op.drop_column('users', 'oauth_provider')
