from __future__ import annotations

from dataclasses import dataclass

from aixm.models.route_portion_type import RoutePortionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RoutePortion(RoutePortionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
