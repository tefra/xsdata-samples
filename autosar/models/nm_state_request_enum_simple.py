from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class NmStateRequestEnumSimple(StrEnum):
    """
    :cvar FULL_COM: This literal represents that case that full
        communication should be possible.
    :cvar NO_COM: This literal represents that case that no
        communication should be possible.
    """

    FULL_COM = "FULL-COM"
    NO_COM = "NO-COM"
