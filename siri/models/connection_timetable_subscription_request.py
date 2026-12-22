from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_timetable_subscription_structure import (
    ConnectionTimetableSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableSubscriptionRequest(
    ConnectionTimetableSubscriptionStructure
):
    """
    Subscription Request for information about Timetabled connections at a
    stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
