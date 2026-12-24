from __future__ import annotations

from dataclasses import dataclass

from aixm.models.survey_control_point_time_slice_type import (
    SurveyControlPointTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurveyControlPointTimeSlice(SurveyControlPointTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
