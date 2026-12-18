from datetime import datetime, timezone

from database.connection import get_connection


def get_current_timestamp():
    return datetime.now(timezone.utc).isoformat()


def start_execution(robot_name):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO robot_executions (
                robot_name,
                status,
                started_at
            )
            VALUES (?, ?, ?)
            """,
            (
                robot_name,
                "RUNNING",
                get_current_timestamp()
            )
        )

        return cursor.lastrowid


def finish_execution(execution_id, processed_count):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE robot_executions
            SET
                status = ?,
                finished_at = ?,
                processed_count = ?
            WHERE id = ?
            """,
            (
                "SUCCESS",
                get_current_timestamp(),
                processed_count,
                execution_id
            )
        )


def fail_execution(execution_id, error_message):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE robot_executions
            SET
                status = ?,
                finished_at = ?,
                error_message = ?
            WHERE id = ?
            """,
            (
                "FAILED",
                get_current_timestamp(),
                str(error_message),
                execution_id
            )
        )