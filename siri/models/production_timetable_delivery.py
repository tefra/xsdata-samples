from __future__ import annotations

from dataclasses import dataclass

from siri.models.production_timetable_delivery_structure import (
    ProductionTimetableDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableDelivery(ProductionTimetableDeliveryStructure):
    """
    Delivery for Production Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
