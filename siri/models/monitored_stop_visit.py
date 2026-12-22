from __future__ import annotations

from dataclasses import dataclass

from siri.models.monitored_stop_visit_structure import (
    MonitoredStopVisitStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoredStopVisit(MonitoredStopVisitStructure):
    """
    A visit to a stop by a VEHICLE as an arrival and /or departure.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
