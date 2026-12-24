from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class PaymentModeEnum1(StrEnum):
    PREPAY = "prepay"
    PAY_ON_ENTRY = "payOnEntry"
    PAY_PRIOR_TO_EXIT = "payPriorToExit"
    PAY_AFTER_EXIT = "payAfterExit"
    PAY_AND_EXIT = "payAndExit"
    OTHER = "other"
    EXTENDED = "_extended"
