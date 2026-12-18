from decimal import Decimal


def reconcile_payments(application_payments, provider_payments):
    results = []

    provider_payments_by_id = {
        payment["payment_id"]: payment
        for payment in provider_payments
    }

    for application_payment in application_payments:
        payment_id = application_payment["payment_id"]

        provider_payment = provider_payments_by_id.get(payment_id)

        if provider_payment is None:
            status = "NOT_FOUND"

        else:
            application_amount = Decimal(str(application_payment["amount"]))
            provider_amount = Decimal(str(provider_payment["amount"]))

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