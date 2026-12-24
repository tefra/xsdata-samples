from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.obstacle_assessment_area import ObstacleAssessmentArea

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ObstacleAssessmentAreaPropertyType(AbstractAixmpropertyType):
    obstacle_assessment_area: ObstacleAssessmentArea | None = field(
        metadata={
            "name": "ObstacleAssessmentArea",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
