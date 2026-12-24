from __future__ import annotations

from dataclasses import dataclass

from aixm.models.route_segment_type import RouteSegmentType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteSegment(RouteSegmentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
