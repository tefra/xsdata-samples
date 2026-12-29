from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SameZoneEnumeration(StrEnum):
    """
    Allowed values for Zone ENTITLEMENT CONSTRAINT.

    Attributes:
        ANY:
        SAME:
        SAME_AS_ORIGIN:
        SAME_AS_DESTINATION:
        SAME_AS_ORIGIN_OR_DESTINATION:
        WITHIN:
        CONTAINING:
        EQUIVALENT:
        DIFFERENT:
        NEIGHBOURING: The Zone mus be connected (neighbour) to at least
            one already allowed. +v2.0
    """

    ANY = "any"
    SAME = "same"
    SAME_AS_ORIGIN = "sameAsOrigin"
    SAME_AS_DESTINATION = "sameAsDestination"
    SAME_AS_ORIGIN_OR_DESTINATION = "sameAsOriginOrDestination"
    WITHIN = "within"
    CONTAINING = "containing"
    EQUIVALENT = "equivalent"
    DIFFERENT = "different"
    NEIGHBOURING = "neighbouring"
