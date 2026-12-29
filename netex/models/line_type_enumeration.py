from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LineTypeEnumeration(StrEnum):
    """
    Allowed values Classification of LINE, including flexible options.
    +v2.0.
    """

    LOCAL = "local"
    URBAN = "urban"
    LONG_DISTANCE = "longDistance"
    EXPRESS = "express"
    SEASONAL = "seasonal"
    REPLACEMENT = "replacement"
    FLEXIBLE = "flexible"
    CORRIDOR_SERVICE = "corridorService"
    MAIN_ROUTE_WITH_FLEXIBLE_ENDS = "mainRouteWithFlexibleEnds"
    FLEXIBLE_AREAS_ONLY = "flexibleAreasOnly"
    HAIL_AND_RIDE_SECTIONS = "hailAndRideSections"
    FIXED_STOP_AREA_WIDE = "fixedStopAreaWide"
    FREE_AREA_AREA_WIDE = "freeAreaAreaWide"
    MIXED_FLEXIBLE = "mixedFlexible"
    MIXED_FLEXIBLE_AND_FIXED = "mixedFlexibleAndFixed"
    FIXED = "fixed"
    OTHER = "other"
