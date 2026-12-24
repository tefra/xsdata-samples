from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.route_portion import RoutePortion

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RoutePortionPropertyType(AbstractAixmpropertyType):
    route_portion: RoutePortion | None = field(
        metadata={
            "name": "RoutePortion",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
