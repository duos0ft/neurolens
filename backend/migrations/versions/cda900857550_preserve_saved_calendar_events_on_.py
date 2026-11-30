"""preserve saved calendar events on conversation deletion

Revision ID: cda900857550
Revises: 86f329af4555
Create Date: 2026-11-30 15:21:33.456374

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "cda900857550"
down_revision: Union[str, Sequence[str], None] = "86f329af4555"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_constraint(
        "calendar_events_source_suggestion_message_check",
        "calendar_events",
        schema="public",
        type_="check",
    )


def downgrade() -> None:
    op.execute(
        """
        UPDATE public.calendar_events
        SET source_suggestion_index = NULL
        WHERE source_message_id IS NULL
          AND source_suggestion_index IS NOT NULL
        """
    )

    op.create_check_constraint(
        "calendar_events_source_suggestion_message_check",
        "calendar_events",
        """
        source_suggestion_index IS NULL
        OR source_message_id IS NOT NULL
        """,
        schema="public",
    )