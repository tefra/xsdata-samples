from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeOperationManoeuvringAreaBaseTypeValue(StrEnum):
    LANDING = "LANDING"
    TAKEOFF = "TAKEOFF"
    TOUCHGO = "TOUCHGO"
    TRAIN_APPROACH = "TRAIN_APPROACH"
    TAXIING = "TAXIING"
    CROSSING = "CROSSING"
    AIRSHOW = "AIRSHOW"
    ALL = "ALL"
