from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class StateManagementLogicalOperatorEnumSimple(StrEnum):
    """
    :cvar LOGICAL_AND: This value represents the semantics of a  logical
        "and"
    :cvar LOGICAL_OR: This value represents the semantics of a logical
        "or"
    """

    LOGICAL_AND = "LOGICAL-AND"
    LOGICAL_OR = "LOGICAL-OR"
