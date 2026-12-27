from app.core.config import Settings


def test_supabase_url_gets_driver_and_ssl():
    url = Settings(database_url="postgresql://u:p@x.pooler.supabase.com:5432/postgres").database_url
    assert url == "postgresql+psycopg://u:p@x.pooler.supabase.com:5432/postgres?sslmode=require"


def test_local_url_keeps_ssl_default():
    assert Settings(database_url="postgresql://u:p@localhost/db").database_url == "postgresql+psycopg://u:p@localhost/db"
