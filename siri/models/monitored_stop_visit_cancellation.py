from __future__ import annotations

from dataclasses import dataclass

from siri.models.monitored_stop_visit_cancellation_structure import (
    MonitoredStopVisitCancellationStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoredStopVisitCancellation(MonitoredStopVisitCancellationStructure):
    """
    Reference to an previously communicated Stop Visit which should now be
    removed from the arrival/departure board for the stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
