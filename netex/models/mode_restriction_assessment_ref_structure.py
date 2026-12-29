from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_mode_restriction_assessment_ref_structure_type import (
    NameOfClassModeRestrictionAssessmentRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ModeRestrictionAssessmentRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a MODE RESTRICTION ASSESSMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ModeRestrictionAssessmentRefStructure
    """

    name_of_ref_class: NameOfClassModeRestrictionAssessmentRefStructureType = field(
        default=NameOfClassModeRestrictionAssessmentRefStructureType.MODE_RESTRICTION_ASSESSMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
