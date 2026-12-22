from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_assessment_structure import (
    AccessibilityAssessmentStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedStopPlaceElementStructure:
    """
    Type for information about the quays affected by an SITUATION.

    :ivar accessibility_assessment: Disruption of accessibility.
    """

    accessibility_assessment: AccessibilityAssessmentStructure | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
