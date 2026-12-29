from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PathDirectionEnumeration(StrEnum):
    """
    Allowed values for flow direction.
    """

    ONE_WAY = "oneWay"
    TWO_WAY = "twoWay"
