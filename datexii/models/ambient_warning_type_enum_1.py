from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class AmbientWarningTypeEnum1(StrEnum):
    ACCOMPANIED_HORSES_CROSSING = "accompaniedHorsesCrossing"
    AIRFIELD = "airfield"
    CATTLE = "cattle"
    FALLING_ROCKS = "fallingRocks"
    INSUFFICIENT_STRUCTURE_GAUGE = "insufficientStructureGauge"
    LOOSE_GRAVEL = "looseGravel"
    MIGRATORY_TOAD_CROSSING = "migratoryToadCrossing"
    OTHER_DANGER = "otherDanger"
    PEDESTRIAN_CROSSING = "pedestrianCrossing"
    POOR_VISIBILITY = "poorVisibility"
    QUAYSIDE_OR_RIVER_BANK = "quaysideOrRiverBank"
    RISK_OF_ICE = "riskOfIce"
    SIDE_WINDS_LEFT = "sideWindsLeft"
    SIDE_WINDS_RIGHT = "sideWindsRight"
    WILD_ANIMALS_CROSSING = "wildAnimalsCrossing"
    EXTENDED = "_extended"
