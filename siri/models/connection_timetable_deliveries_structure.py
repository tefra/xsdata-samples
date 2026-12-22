from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_timetable_delivery import (
    ConnectionTimetableDelivery,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableDeliveriesStructure:
    """
    Type for Deliveries for Connection Timetable Service.

    Used in WSDl.
    """

    connection_timetable_delivery: ConnectionTimetableDelivery = field(
        metadata={
            "name": "ConnectionTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
