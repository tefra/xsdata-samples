from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RoundTripTypeEnumeration(StrEnum):
    """
    Allowed values for ROUND TRIP Type.

    Attributes:
        SINGLE: Single trip
        RETURN: Return trip between the same origin and destination
        RETURN_OUT: Outward part of a return trip.
        RETURN_BACK: Return part of a return trip.
        RETURN_ONLY:
        MULTIPLE: Multi-trip carnet.
    """

    SINGLE = "single"
    RETURN = "return"
    RETURN_OUT = "returnOut"
    RETURN_BACK = "returnBack"
    RETURN_ONLY = "returnOnly"
    MULTIPLE = "multiple"
