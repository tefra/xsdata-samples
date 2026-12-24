from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeFlowConditionOperationBaseTypeValue(StrEnum):
    AND = "AND"
    ANDNOT = "ANDNOT"
    OR = "OR"
    SEQ = "SEQ"
    NONE = "NONE"
