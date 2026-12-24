from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeMilitaryOperationsBaseTypeValue(StrEnum):
    CIVIL = "CIVIL"
    MIL = "MIL"
    JOINT = "JOINT"
