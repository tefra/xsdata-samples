from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class DisplayedNumericalInformationTypeEnum1(StrEnum):
    DISTANCE = "distance"
    HEIGHT = "height"
    LENGTH = "length"
    RATE_OF_INCLINE = "rateOfIncline"
    SECTION_LENGTH = "sectionLength"
    SPEED = "speed"
    WEIGHT = "weight"
    WEIGHT_PER_AXLE = "weightPerAxle"
    WIDTH = "width"
    EXTENDED = "_extended"
