from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_accessibility_assessment_ref_structure_type import (
    NameOfClassAccessibilityAssessmentRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessibilityAssessmentRefStructure(VersionOfObjectRefStructure):
    """
    Type for reference to an ACCESSIBILITY ASSESSMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AccessibilityAssessmentRefStructure
    """

    name_of_ref_class: NameOfClassAccessibilityAssessmentRefStructureType = field(
        default=NameOfClassAccessibilityAssessmentRefStructureType.ACCESSIBILITY_ASSESSMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
