from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_timetable_delivery_structure import (
    ConnectionTimetableDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableDelivery(ConnectionTimetableDeliveryStructure):
    """
    Delivery for Connection Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
