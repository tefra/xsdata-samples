from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PassengerCommsFacilityEnumeration(StrEnum):
    """
    Allowed values for PASSENGER COMMUNICATIONS FACILITY.

    Attributes:
        UNKNOWN:
        FREE_WIFI:
        PUBLIC_WIFI:
        POWER_SUPPLY_SOCKETS:
        TELEPHONE: pti23_21
        AUDIO_ENTERTAINMENT: pti23_14
        VIDEO_ENTERTAINMENT: pti23_15
        BUSINESS_SERVICES: pti23_25
        INTERNET:
        POST_OFFICE:
        POST_BOX:
        USB_APOWER_SOCKET: USB Power Supply with type A plug, and 5V DC
            with minimum 0.5A available.
        USB_CPOWER_SOCKET: USB Power Supply with type C plug, and a
            minimum of 5V DC at 0.5A available.
        OTHER:
    """

    UNKNOWN = "unknown"
    FREE_WIFI = "freeWifi"
    PUBLIC_WIFI = "publicWifi"
    POWER_SUPPLY_SOCKETS = "powerSupplySockets"
    TELEPHONE = "telephone"
    AUDIO_ENTERTAINMENT = "audioEntertainment"
    VIDEO_ENTERTAINMENT = "videoEntertainment"
    BUSINESS_SERVICES = "businessServices"
    INTERNET = "internet"
    POST_OFFICE = "postOffice"
    POST_BOX = "postBox"
    USB_APOWER_SOCKET = "usbAPowerSocket"
    USB_CPOWER_SOCKET = "usbCPowerSocket"
    OTHER = "other"
