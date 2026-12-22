from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class VehicleMonitoringDetailEnumeration(StrEnum):
    """
    Detail Levels for Request.

    :cvar MINIMUM: Return only the minimum amount of optional data for
        each stop event to provide a display, A time, line name and
        destination name.
    :cvar BASIC: Return minimum and other available basic details for
        each stop event. Do not include data on time at next stop or
        destination.
    :cvar NORMAL: Return all basic data, and also arrival times at
        DESTINATION.
    :cvar CALLS: Return all available data for each stop event,
        including previous and onward CALLs with passing times for
        JOURNEY PATTERN.
    """

    MINIMUM = "minimum"
    BASIC = "basic"
    NORMAL = "normal"
    CALLS = "calls"
