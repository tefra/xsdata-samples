from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_timetable_subscription_structure import (
    StopTimetableSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableSubscriptionRequest(StopTimetableSubscriptionStructure):
    """
    Request for a subscription to Stop TimetablesService.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
