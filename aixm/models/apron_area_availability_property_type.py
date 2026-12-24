from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.apron_area_availability import ApronAreaAvailability

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronAreaAvailabilityPropertyType(AbstractAixmpropertyType):
    apron_area_availability: ApronAreaAvailability | None = field(
        metadata={
            "name": "ApronAreaAvailability",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
