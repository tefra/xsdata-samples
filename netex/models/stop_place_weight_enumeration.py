from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class StopPlaceWeightEnumeration(StrEnum):
    """
    Allowed values for INTERCHANGE classification at a STOP PLACE. +v1.1.
    """

    INTERNATIONAL = "international"
    NATIONAL = "national"
    REGIONAL = "regional"
    LOCAL = "local"
