from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.flight_restriction_route import FlightRestrictionRoute

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestrictionRoutePropertyType(AbstractAixmpropertyType):
    flight_restriction_route: FlightRestrictionRoute | None = field(
        metadata={
            "name": "FlightRestrictionRoute",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
