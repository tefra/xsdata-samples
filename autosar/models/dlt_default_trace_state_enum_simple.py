from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DltDefaultTraceStateEnumSimple(StrEnum):
    """
    :cvar DEFAULT_TRACE_STATE_DISABLED: The default trace state is
        disabled
    :cvar DEFAULT_TRACE_STATE_ENABLED: The default trace state is
        enabled
    """

    DEFAULT_TRACE_STATE_DISABLED = "DEFAULT-TRACE-STATE-DISABLED"
    DEFAULT_TRACE_STATE_ENABLED = "DEFAULT-TRACE-STATE-ENABLED"
