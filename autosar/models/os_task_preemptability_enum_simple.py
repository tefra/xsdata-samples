from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class OsTaskPreemptabilityEnumSimple(StrEnum):
    """
    :cvar FULL: Task is preemptable.
    :cvar NONE: Task is not preemptable.
    """

    FULL = "FULL"
    NONE = "NONE"
