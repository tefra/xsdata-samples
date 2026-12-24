from __future__ import annotations

from dataclasses import dataclass, field

from .accessibility_assessment_versioned_child_structure import (
    AccessibilityAssessmentVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessibilityAssessment(AccessibilityAssessmentVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
