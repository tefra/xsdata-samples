from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SameRouteEnumeration(StrEnum):
    """
    Allowed values for Route ENTITLEMENT CONSTRAINT.
    """

    ANY = "any"
    SAME = "same"
    OPPOSITE_DIRECTION = "oppositeDirection"
    DIFFERENT = "different"
