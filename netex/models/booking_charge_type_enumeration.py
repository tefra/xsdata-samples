from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BookingChargeTypeEnumeration(StrEnum):
    """
    Allowed values for BookingPayment +v1.1.

    Attributes:
        FULL_AMOUNT: Purchase and payment.
        BLOCK_FULL_AMOUNT_ON_CARD: The full amount is blocked on card
            against customer’s credit limit but not charged.
        DEPOSIT: Purchase with deferred payment.
        NONE:
        OTHER: Reservation but not necessarily payment.
    """

    FULL_AMOUNT = "fullAmount"
    BLOCK_FULL_AMOUNT_ON_CARD = "blockFullAmountOnCard"
    DEPOSIT = "deposit"
    NONE = "none"
    OTHER = "other"
