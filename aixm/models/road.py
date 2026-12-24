from __future__ import annotations

from dataclasses import dataclass

from aixm.models.road_type import RoadType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Road(RoadType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
