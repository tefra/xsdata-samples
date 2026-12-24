from __future__ import annotations

from dataclasses import dataclass, field

from .mode_restriction_assessment_version_structure import (
    ModeRestrictionAssessmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ModeRestrictionAssessment(ModeRestrictionAssessmentVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
