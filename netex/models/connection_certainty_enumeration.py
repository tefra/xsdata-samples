from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ConnectionCertaintyEnumeration(StrEnum):
    """
    Allowed values for Guaranteed.

    Attributes:
        GUARANTEED: ERA X01: The connection is guaranteed under any
            circumstances.
        NORMALLY_GUARANTEED: ERA X02: The connection is normally
            guaranteed, although the connection time available is
            shorter than the location connection time.
        NOT_GUARANTEED: ERA X03: The connection is not guaranteed,
            although the connection time available is longer than the
            location connection time.
        NEVER_GUARANTEED: ERA X04: The connection is never guaranteed,
            although the connection time available is longer than the
            location connection time.
    """

    GUARANTEED = "guaranteed"
    NORMALLY_GUARANTEED = "normallyGuaranteed"
    NOT_GUARANTEED = "notGuaranteed"
    NEVER_GUARANTEED = "neverGuaranteed"
