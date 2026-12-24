from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class TraceSwitchEnumSimple(StrEnum):
    """
    :cvar TRACE_SWITCH_ARTI: The message will be routed to ARTI-trace
        with minimal runtime influence.
    :cvar TRACE_SWITCH_ARTI_AND_LOG: The message will be routed to ARTI-
        trace and to the logger.
    :cvar TRACE_SWITCH_LOG: The message will be routed to the logger
        that further processes the message to different sinks (see
        LogMode) with different verbosities at runtime.
    :cvar TRACE_SWITCH_NONE: The message will not be routed. No runtime
        resources will be used.
    """

    TRACE_SWITCH_ARTI = "TRACE-SWITCH-ARTI"
    TRACE_SWITCH_ARTI_AND_LOG = "TRACE-SWITCH-ARTI-AND-LOG"
    TRACE_SWITCH_LOG = "TRACE-SWITCH-LOG"
    TRACE_SWITCH_NONE = "TRACE-SWITCH-NONE"
