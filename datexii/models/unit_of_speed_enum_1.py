from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class UnitOfSpeedEnum1(StrEnum):
    KILOMETRES_PER_HOUR = "kilometresPerHour"
    MILES_PER_HOUR = "milesPerHour"
    EXTENDED = "_extended"
