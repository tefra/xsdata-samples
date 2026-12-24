from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeStandbyPowerBaseTypeValue(StrEnum):
    BATTERY = "BATTERY"
    COMMERCIAL = "COMMERCIAL"
    GENERATOR = "GENERATOR"
    UNKNOWN = "UNKNOWN"
    NONE = "NONE"
