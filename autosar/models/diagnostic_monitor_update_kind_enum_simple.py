from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticMonitorUpdateKindEnumSimple(StrEnum):
    """
    :cvar ALWAYS: The value 'always' configures Dem to accept the call
        to SetDTR() regardless of the state of the diagnostics.
    :cvar STEADY: The value 'steady' configures Dem to accept it only
        when debouncing is at the limit.
    """

    ALWAYS = "ALWAYS"
    STEADY = "STEADY"
