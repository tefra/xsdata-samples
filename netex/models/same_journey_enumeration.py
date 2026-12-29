from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SameJourneyEnumeration(StrEnum):
    """
    Allowed values for Journey ENTITLEMENT CONSTRAINT.
    """

    ANY = "any"
    SAME = "same"
    SIMILAR = "similar"
    DIFFERENT = "different"
