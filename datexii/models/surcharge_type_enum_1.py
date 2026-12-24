from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


class SurchargeTypeEnum1(StrEnum):
    RESERVATION = "reservation"
    MOBILE_PAYMENT = "mobilePayment"
    DEPOSIT = "deposit"
    MEMBERSHIP_FEE = "membershipFee"
    EXTENDED = "_extended"
