from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.ground_lighting_availability import GroundLightingAvailability

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GroundLightingAvailabilityPropertyType(AbstractAixmpropertyType):
    ground_lighting_availability: GroundLightingAvailability | None = field(
        metadata={
            "name": "GroundLightingAvailability",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
