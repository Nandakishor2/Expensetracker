from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Union


AmountInput = Union[Decimal, int, float, str]


def rupees_to_paise(amount: AmountInput) -> int:
    """Convert a signed Rupee amount (e.g. 500 or 500.25) into integer Paise."""
    if isinstance(amount, bool):
        raise ValueError("Amount must be a valid number, not boolean")

    try:
        dec = Decimal(str(amount))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"Invalid amount value: {amount!r}") from exc

    if not dec.is_finite():
        raise ValueError("Amount must be a finite number")

    scaled = dec * Decimal(100)
    if scaled != scaled.to_integral_value(rounding=ROUND_HALF_UP):
        raise ValueError("Amount cannot have more than 2 decimal places")

    return int(scaled)


def paise_to_rupees(amount_minor: Union[int, Decimal]) -> float:
    """Convert stored integer Paise (e.g. 50000) back into Rupees (500.0)."""
    if isinstance(amount_minor, bool):
        raise ValueError("Amount must be a valid integer, not boolean")

    try:
        dec = Decimal(amount_minor) / Decimal(100)
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise ValueError(f"Invalid minor amount value: {amount_minor!r}") from exc

    return float(dec.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
