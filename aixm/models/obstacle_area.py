from __future__ import annotations

from dataclasses import dataclass

from aixm.models.obstacle_area_type import ObstacleAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstacleArea(ObstacleAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
