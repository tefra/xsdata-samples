from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class AreaPlacesEnum1(StrEnum):
    AT_BORDERS = "atBorders"
    AT_HIGH_ALTITUDES = "atHighAltitudes"
    IN_BUILT_UP_AREAS = "inBuiltUpAreas"
    IN_FORESTED_AREAS = "inForestedAreas"
    IN_GALLERIES = "inGalleries"
    IN_LOW_LYING_AREAS = "inLowLyingAreas"
    IN_RURAL_AREAS = "inRuralAreas"
    IN_SHADED_AREAS = "inShadedAreas"
    IN_THE_INNER_CITY_AREAS = "inTheInnerCityAreas"
    IN_TUNNELS = "inTunnels"
    ON_BRIDGES = "onBridges"
    ON_DOWNHILL_SECTIONS = "onDownhillSections"
    ON_ELEVATED_SECTIONS = "onElevatedSections"
    ON_ENTERING_OR_LEAVING_TUNNELS = "onEnteringOrLeavingTunnels"
    ON_FLYOVERS = "onFlyovers"
    ON_PASSES = "onPasses"
    ON_UNDERGROUND_SECTIONS = "onUndergroundSections"
    ON_UNDERPASSES = "onUnderpasses"
    EXTENDED = "_extended"
