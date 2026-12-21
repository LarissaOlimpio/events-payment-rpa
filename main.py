import json
from pathlib import Path

from repositories.reconciliation_repository import save_results

from repositories.robot_execution_repository import (
    start_execution,
    finish_execution,
    fail_execution,
)

from services.reconciliation_service import reconcile_payments
from services.execution_metrics_service import (
    display_execution_metrics,
)
from validators.payment_validators import validate_payments

BASE_DIR = Path(__file__).resolve().parent

ROBOT_NAME = "PAYMENT_RECONCILIATION"


def load_json(filename):
    file_path = BASE_DIR / "mocks" / filename

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    execution_id = start_execution(ROBOT_NAME)

    try:
        print(f"Starting robot execution: {execution_id}")

        application_payments = load_json("application_payments.json")
        provider_payments = load_json("provider_payments.json")

        validate_payments(application_payments, "application")
        validate_payments(provider_payments, "provider")

        results = reconcile_payments(
            application_payments,
            provider_payments
        )

        print("\n=== RECONCILIATION RESULTS ===")

        for result in results:
            print(
                f"Payment: {result['payment_id']} "
                f"| Result: {result['status']}"
            )

        save_results(results, execution_id)

        finish_execution(
            execution_id,
            processed_count=len(results)
        )

        print("\nRobot execution completed successfully!")
        display_execution_metrics(execution_id)
    except Exception as error:
        fail_execution(execution_id, str(error))

        print(f"\nRobot execution failed: {error}")
        raise


if __name__ == "__main__":
    main()