from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.unit_availability import UnitAvailability

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnitAvailabilityPropertyType(AbstractAixmpropertyType):
    unit_availability: UnitAvailability | None = field(
        metadata={
            "name": "UnitAvailability",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
