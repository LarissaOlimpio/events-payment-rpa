from decimal import Decimal


def reconcile_payments(application_payments, provider_payments):
    results = []

    application_by_id = {
        payment["payment_id"]: payment
        for payment in application_payments
    }

    provider_by_id = {
        payment["payment_id"]: payment
        for payment in provider_payments
    }

    all_payment_ids = application_by_id.keys() | provider_by_id.keys()

    for payment_id in sorted(all_payment_ids):
        application_payment = application_by_id.get(payment_id)
        provider_payment = provider_by_id.get(payment_id)

        if application_payment is None:
            status = "NOT_FOUND_IN_APPLICATION"

        elif provider_payment is None:
            status = "NOT_FOUND_IN_PROVIDER"

        else:
            application_amount = Decimal(
                str(application_payment["amount"])
            )

            provider_amount = Decimal(
                str(provider_payment["amount"])
            )

            application_status = application_payment["status"]
            provider_status = provider_payment["status"]

            if application_amount != provider_amount:
                status = "AMOUNT_MISMATCH"

            elif (
                application_status == "PAID"
                and provider_status == "APPROVED"
            ):
                status = "RECONCILED"

            elif (
                application_status == "PENDING"
                and provider_status == "PENDING"
            ):
                status = "RECONCILED"

            else:
                status = "STATUS_MISMATCH"

        results.append({
            "payment_id": payment_id,
            "status": status
        })

    return results