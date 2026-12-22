from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_timetable_delivery_structure import (
    StopTimetableDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableDelivery(StopTimetableDeliveryStructure):
    """
    Delivery for Stop Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
