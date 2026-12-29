from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FlexibleLineTypeEnumeration(StrEnum):
    """
    Allowed values for FlexibleLINE TYPE.

    DEPRECATED: please use LineTypeEnumeration for LINE TYPE. -v2.0.
    """

    CORRIDOR_SERVICE = "corridorService"
    MAIN_ROUTE_WITH_FLEXIBLE_ENDS = "mainRouteWithFlexibleEnds"
    FLEXIBLE_AREAS_ONLY = "flexibleAreasOnly"
    HAIL_AND_RIDE_SECTIONS = "hailAndRideSections"
    FIXED_STOP_AREA_WIDE = "fixedStopAreaWide"
    FREE_AREA_AREA_WIDE = "freeAreaAreaWide"
    MIXED_FLEXIBLE = "mixedFlexible"
    MIXED_FLEXIBLE_AND_FIXED = "mixedFlexibleAndFixed"
    FIXED = "fixed"
    NOT_FLEXIBLE = "notFlexible"
    OTHER = "other"
