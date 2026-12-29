from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RequestMethodTypeEnumeration(StrEnum):
    """
    Allowed values for Stop RequestMethod.

    Attributes:
        NONE_REQUIRED: No action required to request stop
        HAND_SIGNAL: Make hand signal to request stop
        TURN_ON_LIGHT: Call number to request stop
        STOP_BUTTON: Press button at stop to request stop
        PHONE_CALL: Call number to request stop
        MOBILE_APP: Use mobile Application to request stop
        SMS: Use Sms to request stop
        SPEAK_TO_DRIVER_ONBOARD: Tell the driver to request stop. Mainly
            used for on demand traffic, where the route depends on where
            passengers want to leave the vehicle. +v1.3.1
        OTHER: Use other method to request stop
    """

    NONE_REQUIRED = "noneRequired"
    HAND_SIGNAL = "handSignal"
    TURN_ON_LIGHT = "turnOnLight"
    STOP_BUTTON = "stopButton"
    PHONE_CALL = "phoneCall"
    MOBILE_APP = "mobileApp"
    SMS = "sms"
    SPEAK_TO_DRIVER_ONBOARD = "speakToDriverOnboard"
    OTHER = "other"
