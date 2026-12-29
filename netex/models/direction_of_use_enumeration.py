from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DirectionOfUseEnumeration(StrEnum):
    """
    Allowed values for direction of use.
    """

    UP = "up"
    DOWN = "down"
    BOTH = "both"
