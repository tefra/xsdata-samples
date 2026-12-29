from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DrivingStyleEnumeration(StrEnum):
    """
    Allowed values for DrivingStyle. +v1.2.2.
    """

    SEDATE = "sedate"
    MODERATE = "moderate"
    FAST = "fast"
    OTHER = "other"
