from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ActivationMeansEnumeration(StrEnum):
    """
    Allowed values for ACTIVATION MEANS.

    Attributes:
        NONE_REQUIRED:
        CHECK_IN:
        USE_OF_VALIDATOR:
        USE_OF_MOBILE_DEVICE:
        AUTOMATIC_BY_TIME:
        AUTOMATIC_BY_PROXIMITY:
        ACCESS_CODE: Activation by entering a code. +v1.2.2
        OTHER:
    """

    NONE_REQUIRED = "noneRequired"
    CHECK_IN = "checkIn"
    USE_OF_VALIDATOR = "useOfValidator"
    USE_OF_MOBILE_DEVICE = "useOfMobileDevice"
    AUTOMATIC_BY_TIME = "automaticByTime"
    AUTOMATIC_BY_PROXIMITY = "automaticByProximity"
    ACCESS_CODE = "accessCode"
    OTHER = "other"
