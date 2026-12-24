from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeHoldingUseBaseTypeValue(StrEnum):
    PT = "PT"
    ARRIVAL = "ARRIVAL"
    MISSED_APPROACH = "MISSED_APPROACH"
    CLIMB = "CLIMB"
    ATC = "ATC"
