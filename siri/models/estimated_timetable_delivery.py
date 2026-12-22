from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_timetable_delivery_structure import (
    EstimatedTimetableDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableDelivery(EstimatedTimetableDeliveryStructure):
    """
    Delivery for Estimated Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
