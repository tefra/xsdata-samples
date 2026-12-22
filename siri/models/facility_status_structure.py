from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_assessment_structure import (
    AccessibilityAssessmentStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.facility_status_enumeration import FacilityStatusEnumeration
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityStatusStructure:
    """
    Description of the status of a MONITORED FACILITY.

    :ivar status: Status of the facility.
    :ivar description: Description of the facility Status. (Unbounded
        since SIRI 2.0)
    :ivar accessibility_assessment: Accessibility of the facility.
    :ivar extensions:
    """

    status: FacilityStatusEnumeration = field(
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    description: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    accessibility_assessment: AccessibilityAssessmentStructure | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
