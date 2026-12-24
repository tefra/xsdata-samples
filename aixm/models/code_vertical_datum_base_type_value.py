from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeVerticalDatumBaseTypeValue(StrEnum):
    EGM_96 = "EGM_96"
    AHD = "AHD"
    NAVD88 = "NAVD88"
