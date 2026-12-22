from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_timetable_request_structure import (
    ConnectionTimetableRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableRequest1(ConnectionTimetableRequestStructure):
    """
    Request for information about timetabled connections at a stop.
    """

    class Meta:
        name = "ConnectionTimetableRequest"
        namespace = "http://www.siri.org.uk/siri"
