from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.estimated_timetable_delivery import EstimatedTimetableDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableDeliveriesStructure:
    """
    Type for Deliveries for Real-time Timetable Service.

    Used in WSDL.
    """

    estimated_timetable_delivery: list[EstimatedTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
