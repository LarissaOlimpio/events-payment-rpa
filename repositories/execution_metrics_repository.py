from database.connection import get_connection


def get_execution_metrics(execution_id):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT
                re.id AS execution_id,
                re.robot_name,
                re.status AS execution_status,

                COUNT(r.id) AS total_payments,

                SUM(
                    CASE WHEN r.status = 'RECONCILED'
                    THEN 1 ELSE 0 END
                ) AS reconciled_count,

                SUM(
                    CASE WHEN r.status = 'AMOUNT_MISMATCH'
                    THEN 1 ELSE 0 END
                ) AS amount_mismatch_count,

                SUM(
                    CASE WHEN r.status = 'STATUS_MISMATCH'
                    THEN 1 ELSE 0 END
                ) AS status_mismatch_count,

               SUM(
                    CASE
                        WHEN r.status IN (
                            'NOT_FOUND_IN_PROVIDER',
                            'NOT_FOUND_IN_APPLICATION'
                        )
                        THEN 1
                        ELSE 0
                    END
                ) AS not_found_count,
                SUM(
                    CASE WHEN r.status = 'NOT_FOUND_IN_PROVIDER'
                    THEN 1 ELSE 0 END
                ) AS not_found_in_provider_count,

                SUM(
                    CASE WHEN r.status = 'NOT_FOUND_IN_APPLICATION'
                    THEN 1 ELSE 0 END
                ) AS not_found_in_application_count,

                ROUND(
                    (julianday(re.finished_at) -
                     julianday(re.started_at)) * 86400,
                    2
                ) AS duration_seconds

            FROM robot_executions re

            LEFT JOIN reconciliations r
                ON r.execution_id = re.id

            WHERE re.id = ?

            GROUP BY
                re.id,
                re.robot_name,
                re.status,
                re.started_at,
                re.finished_at
            """,
            (execution_id,)
        )

        row = cursor.fetchone()

        if row is None:
            return None

        columns = [
            description[0]
            for description in cursor.description
        ]

        return dict(zip(columns, row))