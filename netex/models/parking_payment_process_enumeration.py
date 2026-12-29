from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ParkingPaymentProcessEnumeration(StrEnum):
    """
    Allowed values for PARKING payment process types.

    Attributes:
        FREE:
        PAY_AT_BAY:
        PAY_AND_DISPLAY:
        PAY_AT_EXIT_BOOTH_MANUAL_COLLECTION:
        PAY_AT_MACHINE_ON_FOOT_PRIOR_TO_EXIT:
        PAY_BY_PREPAID_TOKEN:
        PAY_BY_MOBILE_DEVICE:
        PAY_BY_PLATE: +v1.2.2
        PREPAY_FOR_PERMIT: +v1.2.2
        UNDEFINED:
        OTHER:
    """

    FREE = "free"
    PAY_AT_BAY = "payAtBay"
    PAY_AND_DISPLAY = "payAndDisplay"
    PAY_AT_EXIT_BOOTH_MANUAL_COLLECTION = "payAtExitBoothManualCollection"
    PAY_AT_MACHINE_ON_FOOT_PRIOR_TO_EXIT = "payAtMachineOnFootPriorToExit"
    PAY_BY_PREPAID_TOKEN = "payByPrepaidToken"
    PAY_BY_MOBILE_DEVICE = "payByMobileDevice"
    PAY_BY_PLATE = "payByPlate"
    PREPAY_FOR_PERMIT = "prepayForPermit"
    UNDEFINED = "undefined"
    OTHER = "other"
