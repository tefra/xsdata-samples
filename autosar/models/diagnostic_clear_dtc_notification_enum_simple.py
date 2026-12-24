from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticClearDtcNotificationEnumSimple(StrEnum):
    """
    :cvar FINISH: The ClearDtcCallback shall be executed when the DTC
        operation finishes.
    :cvar START: The ClearDtcCallback shall be executed when the DTC
        operation starts.
    """

    FINISH = "FINISH"
    START = "START"
