from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.holding_assessment_time_slice import (
    HoldingAssessmentTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingAssessmentTimeSlicePropertyType:
    holding_assessment_time_slice: HoldingAssessmentTimeSlice = field(
        metadata={
            "name": "HoldingAssessmentTimeSlice",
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
