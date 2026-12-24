from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class WeatherRelatedRoadConditionTypeEnum1(StrEnum):
    BLACK_ICE = "blackIce"
    DEEP_SNOW = "deepSnow"
    DRY = "dry"
    FREEZING_OF_WET_ROADS = "freezingOfWetRoads"
    FREEZING_PAVEMENTS = "freezingPavements"
    FREEZING_RAIN = "freezingRain"
    FRESH_SNOW = "freshSnow"
    GLAZE = "glaze"
    ICE = "ice"
    ICE_BUILD_UP = "iceBuildUp"
    ICE_WITH_WHEEL_BAR_TRACKS = "iceWithWheelBarTracks"
    ICY_PATCHES = "icyPatches"
    LOOSE_SNOW = "looseSnow"
    MOIST = "moist"
    NORMAL_WINTER_CONDITIONS_FOR_PEDESTRIANS = (
        "normalWinterConditionsForPedestrians"
    )
    NOT_DRY = "notDry"
    PACKED_SNOW = "packedSnow"
    RIME = "rime"
    ROAD_SURFACE_MELTING = "roadSurfaceMelting"
    SLIPPERY = "slippery"
    SLUSH_ON_ROAD = "slushOnRoad"
    SLUSH_STRINGS = "slushStrings"
    SNOW = "snow"
    SNOW_DRIFTS = "snowDrifts"
    SNOW_ON_PAVEMENT = "snowOnPavement"
    WET_AND_ICY_ROAD = "wetAndIcyRoad"
    SNOW_ON_THE_ROAD = "snowOnTheRoad"
    WET_ICY_PAVEMENT = "wetIcyPavement"
    STREAMING_WATER = "streamingWater"
    SURFACE_WATER = "surfaceWater"
    WET = "wet"
    OTHER = "other"
    EXTENDED = "_extended"
