from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeOperationAirportHeliportBaseTypeValue(StrEnum):
    LANDING = "LANDING"
    TAKEOFF = "TAKEOFF"
    TOUCHGO = "TOUCHGO"
    TRAIN_APPROACH = "TRAIN_APPROACH"
    ALTN_LANDING = "ALTN_LANDING"
    AIRSHOW = "AIRSHOW"
    ALL = "ALL"
