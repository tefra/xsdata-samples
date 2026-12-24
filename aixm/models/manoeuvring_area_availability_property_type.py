from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.manoeuvring_area_availability import (
    ManoeuvringAreaAvailability,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ManoeuvringAreaAvailabilityPropertyType(AbstractAixmpropertyType):
    manoeuvring_area_availability: ManoeuvringAreaAvailability | None = field(
        metadata={
            "name": "ManoeuvringAreaAvailability",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
