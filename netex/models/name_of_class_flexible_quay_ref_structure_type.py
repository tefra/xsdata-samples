from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFlexibleQuayRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FlexibleQuay.
    """

    FLEXIBLE_AREA = "FlexibleArea"
    FLEXIBLE_QUAY = "FlexibleQuay"
    HAIL_AND_RIDE_AREA = "HailAndRideArea"
