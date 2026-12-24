from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class ExecutionTimeTypeEnumSimple(StrEnum):
    """
    :cvar GROSS: Indicates that the given execution time is the time
        used to execute the
        [ARMetaClassRole{executable}{ExecutionTimeConstraint}] WITHOUT
        any interruption and WITH external calls.
    :cvar NET: Indicates that the given execution time is the time used
        to execute the
        [ARMetaClassRole{executable}{ExecutionTimeConstraint}] WITHOUT
        any interruption and WITHOUT any external calls.
    """

    GROSS = "GROSS"
    NET = "NET"
