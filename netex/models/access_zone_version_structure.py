from __future__ import annotations

from dataclasses import dataclass, field

from .accessibility_assessment_versioned_child_structure import (
    AccessibilityAssessmentVersionedChildStructure,
)
from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessZoneVersionStructure(ZoneVersionStructure):
    """
    Type for an ACCESS ZONE.

    Attributes:
        accessibility_assessment: Accessibility values associated with
            ACCESS ZONE.
        all_areas_wheelchair_accessible: Whether all areas of the ACCESS
            ZONE are wheelchair accessible.
    """

    class Meta:
        name = "AccessZone_VersionStructure"

    accessibility_assessment: (
        AccessibilityAssessmentVersionedChildStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    all_areas_wheelchair_accessible: bool | None = field(
        default=None,
        metadata={
            "name": "AllAreasWheelchairAccessible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
