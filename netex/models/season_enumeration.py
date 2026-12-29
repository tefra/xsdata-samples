from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SeasonEnumeration(StrEnum):
    """
    Allowed values for Season.
    """

    SPRING = "Spring"
    SUMMER = "Summer"
    AUTUMN = "Autumn"
    WINTER = "Winter"
    PERENNIALLY = "Perennially"
