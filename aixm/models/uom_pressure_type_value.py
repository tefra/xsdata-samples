from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class UomPressureTypeValue(StrEnum):
    PA = "PA"
    MPA = "MPA"
    PSI = "PSI"
    BAR = "BAR"
    TORR = "TORR"
    ATM = "ATM"
    HPA = "HPA"
