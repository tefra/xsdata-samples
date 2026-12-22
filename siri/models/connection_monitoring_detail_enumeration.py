from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ConnectionMonitoringDetailEnumeration(StrEnum):
    """
    Detail Levels for Connection Monitoring Request.

    :cvar MINIMUM: Return only the minimum amount of optional data for
        each Stop Visit to provide a display, A time at stop, LINE name
        and destination name.
    :cvar BASIC: Return minimum and other available basic details for
        each Stop Visit. Do not include data on times at next stop or
        destination.
    :cvar NORMAL: Return all basic data, and also origin VIA points and
        destination.
    :cvar FULL: Return all available data for each Stop Visit, including
        calls.
    """

    MINIMUM = "minimum"
    BASIC = "basic"
    NORMAL = "normal"
    FULL = "full"
