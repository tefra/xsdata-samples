from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_timetable_request_structure import (
    StopTimetableRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableRequest1(StopTimetableRequestStructure):
    """
    Request for information about Stop Visits, i.e. arrival and departure
    at a stop.
    """

    class Meta:
        name = "StopTimetableRequest"
        namespace = "http://www.siri.org.uk/siri"
