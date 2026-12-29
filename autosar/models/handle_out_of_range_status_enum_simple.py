from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class HandleOutOfRangeStatusEnumSimple(StrEnum):
    """
    :cvar INDICATE: The RTE sets the return status to RTE_E_OUT_OF_RANGE
        if the received value is out of range and the attribute
        handleOutOfRange is not set to "none" or "invalid".
    :cvar SILENT: The RTE sets the return status to RTE_E_INVALID if
        handleOutOfRange is set to invalid.

        The RTE sets the return status to RTE_E_OK in all the other
        cases of handleOutOfRange.
    """

    INDICATE = "INDICATE"
    SILENT = "SILENT"
