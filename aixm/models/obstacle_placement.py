from __future__ import annotations

from dataclasses import dataclass

from aixm.models.obstacle_placement_type import ObstaclePlacementType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstaclePlacement(ObstaclePlacementType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
