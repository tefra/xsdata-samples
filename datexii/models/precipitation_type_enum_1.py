from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class PrecipitationTypeEnum1(StrEnum):
    CLEAR_ICE = "clearIce"
    DEW = "dew"
    DIAMOND_DUST = "diamondDust"
    DRIZZLE = "drizzle"
    FREEZING_RAIN = "freezingRain"
    GLAZE = "glaze"
    HAIL = "hail"
    HARD_RIME = "hardRime"
    HOAR_FROST = "hoarFrost"
    ICE_CRYSTALS = "iceCrystals"
    ICE_PELLETS = "icePellets"
    LIQUID_FREEZING = "liquidFreezing"
    LIQUID_NOT_FREEZING = "liquidNotFreezing"
    NO_PRECIPITATION = "noPrecipitation"
    RAIN = "rain"
    RIME = "rime"
    SLEET = "sleet"
    SMALL_HAIL = "smallHail"
    SNOW = "snow"
    SNOW_GRAINS = "snowGrains"
    SNOW_PELLETS = "snowPellets"
    SOFT_RIME = "softRime"
    SOLID = "solid"
    WET_SNOW = "wetSnow"
    WHITE_DEV = "whiteDev"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
