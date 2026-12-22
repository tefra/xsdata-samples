from __future__ import annotations

from dataclasses import dataclass

from siri.models.production_timetable_request_structure import (
    ProductionTimetableRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableRequest1(ProductionTimetableRequestStructure):
    """
    Request for daily production timetables.
    """

    class Meta:
        name = "ProductionTimetableRequest"
        namespace = "http://www.siri.org.uk/siri"
