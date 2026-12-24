from __future__ import annotations

from dataclasses import dataclass

from aixm.models.obstacle_assessment_area_type import (
    ObstacleAssessmentAreaType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstacleAssessmentArea(ObstacleAssessmentAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
