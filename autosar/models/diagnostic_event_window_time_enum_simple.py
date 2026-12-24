from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticEventWindowTimeEnumSimple(StrEnum):
    """
    :cvar EVENT_WINDOW_CURRENT_AND_FOLLOWING_CYCLE: This means that the
        window extends to this and the following cycle.
    :cvar EVENT_WINDOW_CURRENT_CYCLE: This means that the window extents
        without a border.
    :cvar EVENT_WINDOW_INFINITE: This means that the window extents
        without a border.
    :cvar INFINITE_TIME_TO_RESPONSE: This value specifies that the event
        window shall stay active for an infinite amount of time (e.g.
        open window until power off).
    :cvar POWER_WINDOW_TIME: This enumeration value specifies that the
        server shall send response on event messages until the server is
        powered down. The server stops sending response on event
        messages with the power down and will send no more response on
        event messages after server is up again.
    """

    EVENT_WINDOW_CURRENT_AND_FOLLOWING_CYCLE = (
        "EVENT-WINDOW-CURRENT-AND-FOLLOWING-CYCLE"
    )
    EVENT_WINDOW_CURRENT_CYCLE = "EVENT-WINDOW-CURRENT-CYCLE"
    EVENT_WINDOW_INFINITE = "EVENT-WINDOW-INFINITE"
    INFINITE_TIME_TO_RESPONSE = "INFINITE-TIME-TO-RESPONSE"
    POWER_WINDOW_TIME = "POWER-WINDOW-TIME"
