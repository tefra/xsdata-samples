from __future__ import annotations

from dataclasses import dataclass

from aixm.models.route_availability_type import RouteAvailabilityType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteAvailability(RouteAvailabilityType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
