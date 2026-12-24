from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airport_heliport_availability import (
    AirportHeliportAvailability,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportAvailabilityPropertyType(AbstractAixmpropertyType):
    airport_heliport_availability: AirportHeliportAvailability | None = field(
        metadata={
            "name": "AirportHeliportAvailability",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
