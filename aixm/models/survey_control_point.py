from __future__ import annotations

from dataclasses import dataclass

from aixm.models.survey_control_point_type import SurveyControlPointType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurveyControlPoint(SurveyControlPointType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
