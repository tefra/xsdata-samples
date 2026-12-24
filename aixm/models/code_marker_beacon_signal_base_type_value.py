from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeMarkerBeaconSignalBaseTypeValue(StrEnum):
    FAN = "FAN"
    LOW_PWR_FAN = "LOW_PWR_FAN"
    Z = "Z"
    BONES = "BONES"
