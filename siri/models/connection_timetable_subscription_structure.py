from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.connection_timetable_request_1 import (
    ConnectionTimetableRequest1,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Type for Subscription Request for Connection Protection.
    """

    connection_timetable_request: ConnectionTimetableRequest1 = field(
        metadata={
            "name": "ConnectionTimetableRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
