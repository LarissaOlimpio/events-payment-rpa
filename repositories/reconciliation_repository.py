from datetime import datetime, timezone

from database.connection import get_connection


def save_results(results, execution_id):
    execution_date = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        connection.executemany(
            """
            INSERT INTO reconciliations (
                execution_id,
                payment_id,
                status,
                executed_at
            )
            VALUES (?, ?, ?, ?)
            """,
            [
                (
                    execution_id,
                    result["payment_id"],
                    result["status"],
                    execution_date
                )
                for result in results
            ]
        )


def get_reconciliation_history():
    with get_connection() as connection:
        cursor = connection.execute("""
            SELECT
                id,
                execution_id,
                payment_id,
                status,
                executed_at
            FROM reconciliations
            ORDER BY id DESC
        """)

        return cursor.fetchall()