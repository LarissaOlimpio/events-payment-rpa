from pathlib import Path

from database.connection import get_connection


MIGRATIONS_DIR = Path(__file__).resolve().parent / "migrations"


def run_migrations():
    migration_files = sorted(MIGRATIONS_DIR.glob("*.sql"))

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS schema_migrations (
                version TEXT PRIMARY KEY,
                applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        applied_migrations = {
            row[0]
            for row in connection.execute(
                "SELECT version FROM schema_migrations"
            )
        }

        for migration_file in migration_files:
            version = migration_file.name

            if version in applied_migrations:
                continue

            sql = migration_file.read_text(encoding="utf-8")

            try:
                connection.execute("BEGIN")

                connection.executescript(sql)

                connection.execute(
                    """
                    INSERT INTO schema_migrations (version)
                    VALUES (?)
                    """,
                    (version,)
                )

                connection.commit()

                print(f"Migration applied: {version}")

            except Exception:
                connection.rollback()
                raise


if __name__ == "__main__":
    run_migrations()