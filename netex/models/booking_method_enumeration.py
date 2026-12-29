from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BookingMethodEnumeration(StrEnum):
    """
    Allowed values for Flexible Booking method.

    Attributes:
        CALL_DRIVER:
        CALL_OFFICE:
        ONLINE:
        OTHER:
        PHONE_AT_STOP:
        TEXT:
        MOBILE_APP: +v1.2.2
        AT_OFFICE: +v1.2.2
        NONE:
    """

    CALL_DRIVER = "callDriver"
    CALL_OFFICE = "callOffice"
    ONLINE = "online"
    OTHER = "other"
    PHONE_AT_STOP = "phoneAtStop"
    TEXT = "text"
    MOBILE_APP = "mobileApp"
    AT_OFFICE = "atOffice"
    NONE = "none"
