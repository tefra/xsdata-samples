from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_assessment_structure import (
    AccessibilityAssessmentStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.vehicle_in_formation_status_enumeration import (
    VehicleInFormationStatusEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleInFormationStatusStructure:
    """
    Description of the status of a monitored vehicle.

    :ivar status: Status of vehicle.
    :ivar description: Description of the status of a formation or a
        vehicle within the formation.
    :ivar accessibility_assessment: Accessibility of the formation or a
        vehicle within the formation.
    :ivar extensions:
    """

    status: VehicleInFormationStatusEnumeration = field(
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
