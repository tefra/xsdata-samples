from __future__ import annotations

from dataclasses import dataclass

from siri.models.production_timetable_subscription_structure import (
    ProductionTimetableSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableSubscriptionRequest(
    ProductionTimetableSubscriptionStructure
):
    """
    Request for a subscription to the Production Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
