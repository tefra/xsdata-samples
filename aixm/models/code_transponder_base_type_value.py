from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeTransponderBaseTypeValue(StrEnum):
    MODE_1 = "MODE_1"
    MODE_2 = "MODE_2"
    MODE_3_A = "MODE_3A"
    MODE_4 = "MODE_4"
    MODE_5 = "MODE_5"
    MODE_C = "MODE_C"
    MODE_S = "MODE_S"
