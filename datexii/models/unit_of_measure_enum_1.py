from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class UnitOfMeasureEnum1(StrEnum):
    FEET = "feet"
    FEET_AND_INCHES = "feetAndInches"
    KILOMETRES = "kilometres"
    KILOMETRES_PER_HOUR = "kilometresPerHour"
    METRES = "metres"
    MILES = "miles"
    MILES_PER_HOUR = "milesPerHour"
    PERCENTAGE = "percentage"
    TONNES = "tonnes"
    YARDS = "yards"
    EXTENDED = "_extended"
