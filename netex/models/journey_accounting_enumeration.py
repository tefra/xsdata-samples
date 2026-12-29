from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class JourneyAccountingEnumeration(StrEnum):
    """
    Allowed values for Accounting Coverage.

    Attributes:
        CONTRACT: ERA X01: The connection is guaranteed under any
            circumstances.
        SUBSIDY: ERA X02: The connection is normally guaranteed,
            although the connection time available is shorter than the
            location connection time.
        OTHER: ERA X03: The connection is not guaranteed, although the
            connection time available is longer than the location
            connection time.
    """

    CONTRACT = "contract"
    SUBSIDY = "subsidy"
    OTHER = "other"
