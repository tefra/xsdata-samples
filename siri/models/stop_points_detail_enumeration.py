from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class StopPointsDetailEnumeration(StrEnum):
    """
    Detail Levels for Stop Points Discovery Request. (since SIRI 2.0).

    :cvar MINIMUM: Return only the name and identifier of the stop.
    :cvar NORMAL: Return name, dientifier and coordinates of the stop.
    :cvar FULL: Return all available data for each stop.
    """

    MINIMUM = "minimum"
    NORMAL = "normal"
    FULL = "full"
