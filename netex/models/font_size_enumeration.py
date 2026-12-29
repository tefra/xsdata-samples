from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FontSizeEnumeration(StrEnum):
    """
    Allowed values for size of font. +v1.1.
    """

    VERY_SMALL = "verySmall"
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"
    VERY_LARGE = "veryLarge"
