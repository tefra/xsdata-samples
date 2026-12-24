from __future__ import annotations

from dataclasses import dataclass

from aixm.models.holding_assessment_type import HoldingAssessmentType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingAssessment(HoldingAssessmentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
