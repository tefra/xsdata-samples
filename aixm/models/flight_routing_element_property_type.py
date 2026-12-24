from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.flight_routing_element import FlightRoutingElement

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRoutingElementPropertyType(AbstractAixmpropertyType):
    flight_routing_element: FlightRoutingElement | None = field(
        metadata={
            "name": "FlightRoutingElement",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
