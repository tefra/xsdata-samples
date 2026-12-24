from __future__ import annotations

from dataclasses import dataclass

from aixm.models.en_route_segment_point_type import EnRouteSegmentPointType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class EnRouteSegmentPoint(EnRouteSegmentPointType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
