from __future__ import annotations

from dataclasses import dataclass

from aixm.models.flight_routing_element_type import FlightRoutingElementType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRoutingElement(FlightRoutingElementType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
