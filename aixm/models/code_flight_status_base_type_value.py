from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeFlightStatusBaseTypeValue(StrEnum):
    HEAD = "HEAD"
    STATE = "STATE"
    HUM = "HUM"
    HOSP = "HOSP"
    SAR = "SAR"
    ALL = "ALL"
    EMERGENCY = "EMERGENCY"
