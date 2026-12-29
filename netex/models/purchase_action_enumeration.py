from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PurchaseActionEnumeration(StrEnum):
    """
    Allowed values for Purchase Action +v1.1.

    Attributes:
        PURCHASE: Purchase and payment.
        ORDER_WITHOUT_PAYMENT: Purchase with deferred payment.
        RESERVE: Reservation but not necessarily payment
        PAY_FOR_PREVIOUS_ORDER: Payment for previously ordered service.
        SUBSCRIBE:
        PAY_INSTALLMENT:
        OTHER:
    """

    PURCHASE = "purchase"
    ORDER_WITHOUT_PAYMENT = "orderWithoutPayment"
    RESERVE = "reserve"
    PAY_FOR_PREVIOUS_ORDER = "payForPreviousOrder"
    SUBSCRIBE = "subscribe"
    PAY_INSTALLMENT = "payInstallment"
    OTHER = "other"
