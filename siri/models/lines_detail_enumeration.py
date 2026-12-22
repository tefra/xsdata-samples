from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class LinesDetailEnumeration(StrEnum):
    """
    Detail Levels for Lines Discovery Request. (since SIRI 2.0).

    :cvar MINIMUM: Return only the name and identifier of the stop.
    :cvar NORMAL: Return name, dientifier and coordinates of the stop.
    :cvar STOPS:
    :cvar FULL: Return all available data for each stop.
    """

    MINIMUM = "minimum"
    NORMAL = "normal"
    STOPS = "stops"
    FULL = "full"
