from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FareClassEnumeration(StrEnum):
    """
    Values for Fare Class Facility.

    Attributes:
        UNKNOWN: pti23_0
        FIRST_CLASS: pti23_6
        SECOND_CLASS: pti23_7
        THIRD_CLASS: pti23_8
        PREFERENTE:
        PREMIUM_CLASS: pti23_6_1
        BUSINESS_CLASS: Business Class - pti23_10
        STANDARD_CLASS: Standard class Add pti23_7
        TURISTA:
        ECONOMY_CLASS: pti23_9
        ANY:
    """

    UNKNOWN = "unknown"
    FIRST_CLASS = "firstClass"
    SECOND_CLASS = "secondClass"
    THIRD_CLASS = "thirdClass"
    PREFERENTE = "preferente"
    PREMIUM_CLASS = "premiumClass"
    BUSINESS_CLASS = "businessClass"
    STANDARD_CLASS = "standardClass"
    TURISTA = "turista"
    ECONOMY_CLASS = "economyClass"
    ANY = "any"
