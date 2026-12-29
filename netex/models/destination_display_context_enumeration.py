from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DestinationDisplayContextEnumeration(StrEnum):
    """
    Allowed values for DestinationDisplayContext. +v1.1.
    """

    ANY = "any"
    CONTINUE_TO = "continueTo"
    ENDS_AT = "endsAt"
    TRANSFER_AT = "transferAt"
    VIA = "via"
    IN_MESSAGE = "inMessage"
    UNKNOWN = "unknown"
