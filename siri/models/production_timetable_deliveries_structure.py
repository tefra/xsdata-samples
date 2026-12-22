from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.production_timetable_delivery import (
    ProductionTimetableDelivery,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableDeliveriesStructure:
    """
    Type for deliveries of production timetable service.

    Used in WSDL.
    """

    production_timetable_delivery: list[ProductionTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ProductionTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
