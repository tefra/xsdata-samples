from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.en_route_segment_point import EnRouteSegmentPoint

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class EnRouteSegmentPointPropertyType(AbstractAixmpropertyType):
    en_route_segment_point: EnRouteSegmentPoint | None = field(
        metadata={
            "name": "EnRouteSegmentPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
