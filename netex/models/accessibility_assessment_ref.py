from __future__ import annotations

from dataclasses import dataclass

from .accessibility_assessment_ref_structure import (
    AccessibilityAssessmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessibilityAssessmentRef(AccessibilityAssessmentRefStructure):
    """
    Reference to an ACCESSIBILITY ASSESSMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
