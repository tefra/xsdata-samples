from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class StopVisitTypeEnumeration(StrEnum):
    """
    Visit Types to Return.

    :cvar ALL: Return all Stop Visits.
    :cvar ARRIVALS: Return only arrival Stop Visits.
    :cvar DEPARTURES: Return only departure Stop Visits.
    """

    ALL = "all"
    ARRIVALS = "arrivals"
    DEPARTURES = "departures"
