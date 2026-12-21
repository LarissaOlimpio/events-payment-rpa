from repositories.execution_metrics_repository import (
    get_execution_metrics,
)


def display_execution_metrics(execution_id):
    metrics = get_execution_metrics(execution_id)

    if metrics is None:
        print("Execution not found.")
        return

    print("\n=== EXECUTION METRICS ===")

    print(f"Execution ID: {metrics['execution_id']}")
    print(f"Robot: {metrics['robot_name']}")
    print(f"Status: {metrics['execution_status']}")

    print(f"Total payments: {metrics['total_payments']}")
    print(f"Reconciled: {metrics['reconciled_count']}")
    print(f"Amount mismatches: {metrics['amount_mismatch_count']}")
    print(f"Status mismatches: {metrics['status_mismatch_count']}")
    print(f"Not found: {metrics['not_found_count']}")
    print("Not found in provider:"
          f"{metrics['not_found_in_provider_count']}")
    print("Not found in application: "
        f"{metrics['not_found_in_application_count']}"
    )

    duration = metrics["duration_seconds"]

    if duration is not None:
        print(f"Duration: {duration:.2f} seconds")
    else:
        print("Duration: Not available")