from decimal import Decimal, InvalidOperation


APPLICATION_STATUSES = {"PAID", "PENDING"}
PROVIDER_STATUSES = {"APPROVED", "PENDING"}

SUPPORTED_CURRENCIES = {"BRL"}


class PaymentValidationError(ValueError):
    pass


def validate_payments(payments, source):
    if source not in {"application", "provider"}:
        raise ValueError(f"Unknown payment source: {source}")

    if not isinstance(payments, list):
        raise PaymentValidationError(
            f"{source}: expected a list of payments."
        )

    allowed_statuses = (
        APPLICATION_STATUSES
        if source == "application"
        else PROVIDER_STATUSES
    )

    seen_ids = set()

    for index, payment in enumerate(payments, start=1):
        if not isinstance(payment, dict):
            raise PaymentValidationError(
                f"{source}: payment at position {index} "
                "must be an object."
            )

        payment_id = payment.get("payment_id")

        if not isinstance(payment_id, str) or not payment_id.strip():
            raise PaymentValidationError(
                f"{source}: invalid payment_id "
                f"at position {index}."
            )

        if payment_id in seen_ids:
            raise PaymentValidationError(
                f"{source}: duplicate payment_id '{payment_id}'."
            )

        seen_ids.add(payment_id)

        amount = payment.get("amount")

        if (
            amount is None
            or isinstance(amount, bool)
            or not isinstance(amount, (str, int, float, Decimal))
        ):
            raise PaymentValidationError(
                f"{source}: invalid amount for '{payment_id}'."
            )

        try:
            decimal_amount = Decimal(str(amount))
        except InvalidOperation as error:
            raise PaymentValidationError(
                f"{source}: invalid amount for '{payment_id}'."
            ) from error

        if not decimal_amount.is_finite():
            raise PaymentValidationError(
                f"{source}: non-finite amount for '{payment_id}'."
            )

        if decimal_amount <= 0:
            raise PaymentValidationError(
                f"{source}: amount must be positive "
                f"for '{payment_id}'."
            )

        if decimal_amount != decimal_amount.quantize(
            Decimal("0.01")
        ):
            raise PaymentValidationError(
                f"{source}: amount must have at most "
                f"two decimal places for '{payment_id}'."
            )

        currency = payment.get("currency")

        if currency not in SUPPORTED_CURRENCIES:
            raise PaymentValidationError(
                f"{source}: unsupported currency "
                f"for '{payment_id}'."
            )

        status = payment.get("status")

        if status not in allowed_statuses:
            raise PaymentValidationError(
                f"{source}: invalid status "
                f"for '{payment_id}': {status}"
            )

    return payments