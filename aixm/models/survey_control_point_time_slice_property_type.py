from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.survey_control_point_time_slice import (
    SurveyControlPointTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurveyControlPointTimeSlicePropertyType:
    survey_control_point_time_slice: SurveyControlPointTimeSlice = field(
        metadata={
            "name": "SurveyControlPointTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
