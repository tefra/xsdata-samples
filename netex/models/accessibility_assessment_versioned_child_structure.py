from __future__ import annotations

from dataclasses import dataclass, field

from .accessibility_limitations_rel_structure import (
    AccessibilityLimitationsRelStructure,
)
from .entity_in_version_structure import VersionedChildStructure
from .limitation_status_enumeration import LimitationStatusEnumeration
from .multilingual_string import MultilingualString
from .suitabilities_rel_structure import SuitabilitiesRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessibilityAssessmentVersionedChildStructure(VersionedChildStructure):
    """
    Type for ACCESSIBILITY ASSESSMENT.

    Attributes:
        mobility_impaired_access: Summary indication as to whether the
            component is considered to be accessible or not.
        limitations: The ACCESSIBILITY LIMITATION that apply to
            component.
        suitabilities: The SUITABILITY of the component to meet specific
            user needs.
        comment: Comment on accessibility.
    """

    class Meta:
        name = "AccessibilityAssessment_VersionedChildStructure"

    mobility_impaired_access: LimitationStatusEnumeration = field(
        metadata={
            "name": "MobilityImpairedAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    limitations: AccessibilityLimitationsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    suitabilities: SuitabilitiesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    comment: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Comment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
