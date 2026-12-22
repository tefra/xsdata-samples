from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_timetable_request_structure import (
    EstimatedTimetableRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableRequest1(EstimatedTimetableRequestStructure):
    """
    Request for information about the estimated timetable.
    """

    class Meta:
        name = "EstimatedTimetableRequest"
        namespace = "http://www.siri.org.uk/siri"
