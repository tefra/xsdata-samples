from __future__ import annotations

from dataclasses import dataclass, field

from .accessibility_assessment import AccessibilityAssessment
from .class_of_use_ref import ClassOfUseRef
from .deck_level_ref import DeckLevelRef
from .fare_class_enumeration import FareClassEnumeration
from .onboard_space_version_structure import OnboardSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckComponentVersionStructure(OnboardSpaceVersionStructure):
    """
    Type for a DECK COMPONENT.

    Attributes:
        public_use: Whether DECK COMPONENT is for public use. Default is
            true.
        deck_level_ref:
        class_of_use_ref:
        fare_class: Edit care class for which capacity is specified.
            Default is any, i.e. capacity is for all classes.
        accessibility_assessment:
    """

    class Meta:
        name = "DeckComponent_VersionStructure"

    public_use: bool | None = field(
        default=None,
        metadata={
            "name": "PublicUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    deck_level_ref: DeckLevelRef | None = field(
        default=None,
        metadata={
            "name": "DeckLevelRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    class_of_use_ref: ClassOfUseRef | None = field(
        default=None,
        metadata={
            "name": "ClassOfUseRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_class: FareClassEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "any",
        },
    )
    accessibility_assessment: AccessibilityAssessment | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
