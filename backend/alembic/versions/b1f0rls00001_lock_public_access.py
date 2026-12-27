"""Bật RLS và thu hồi quyền của API công khai Supabase"""
from alembic import op

revision = "b1f0rls00001"
down_revision = "c7483a20bd61"
branch_labels = None
depends_on = None

TABLES = ("users", "sessions", "email_tokens", "alembic_version")


def upgrade() -> None:
    for t in TABLES:
        op.execute(f"ALTER TABLE {t} ENABLE ROW LEVEL SECURITY")
    # Vai trò anon/authenticated chỉ có trên Supabase
    for role in ("anon", "authenticated"):
        op.execute(f"""DO $$ BEGIN
            IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = '{role}') THEN
                REVOKE ALL ON {", ".join(TABLES)} FROM {role};
                REVOKE ALL ON SEQUENCE users_id_seq FROM {role};
            END IF;
        END $$""")


def downgrade() -> None:
    # Không tự mở lại quyền công khai
    pass
