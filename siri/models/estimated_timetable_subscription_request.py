from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_timetable_subscription_structure import (
    EstimatedTimetableSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableSubscriptionRequest(
    EstimatedTimetableSubscriptionStructure
):
    """
    Request for a subscription to the Estimated Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
