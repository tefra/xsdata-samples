from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.flight_restriction_level import FlightRestrictionLevel

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestrictionLevelPropertyType(AbstractAixmpropertyType):
    flight_restriction_level: FlightRestrictionLevel | None = field(
        metadata={
            "name": "FlightRestrictionLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
