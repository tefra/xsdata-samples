from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class TimingClockSubtypesEnum(StrEnum):
    TDLET_ZONE_CLOCK = "TDLET-ZONE-CLOCK"
    TIMING_CLOCK = "TIMING-CLOCK"
