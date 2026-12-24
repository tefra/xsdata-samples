from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeLogicalOperatorBaseTypeValue(StrEnum):
    AND = "AND"
    OR = "OR"
    NOT = "NOT"
    NONE = "NONE"
