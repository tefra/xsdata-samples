from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class RefundTypeEnum2(StrEnum):
    SURCHARGE_NON_REFUNDABLE = "surchargeNonRefundable"
    SURCHARGE_PARTIALLY_REFUNDABLE = "surchargePartiallyRefundable"
    SURCHARGE_FULLY_REFUNDABLE = "surchargeFullyRefundable"
    EXTENDED = "_extended"
