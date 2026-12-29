from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .access_mode_enumeration import AccessModeEnumeration
from .accessibility_assessment import AccessibilityAssessment
from .addressable_place_version_structure import (
    AddressablePlaceVersionStructure,
)
from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .covered_enumeration import CoveredEnumeration
from .gated_enumeration import GatedEnumeration
from .lighting_enumeration import LightingEnumeration
from .multilingual_string import MultilingualString
from .presentation_structure import PresentationStructure
from .public_use_enumeration import PublicUseEnumeration
from .site_facility_sets_rel_structure import SiteFacilitySetsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteElementVersionStructure(AddressablePlaceVersionStructure):
    """
    Type for a SITE ELEMENT.

    Attributes:
        accessibility_assessment:
        access_modes: Allowed MODEs to access SITE ELEMENT.
        name_suffix: Further suffix to name that may be used in some
            contexts.
        alternative_names: Alternative names.
        cross_road: Name of a Road that crosses the Road the street near
            the SITE ELEMENT that can be used to describe its relative
            location.
        landmark: Name of a Landmark near the SITE ELEMENT that can be
            used to describe its relative location.
        public_use: Whether the component is available for public use or
            is restricted.
        covered: Whether the component is Indoors or outdoors. Default
            is Indoors.
        gated: Whether the component is within a gated area or freely
            accessible without a pass or ticket.
        lighting: Whether the component is lit or not. Default is well
            Lit.
        all_areas_wheelchair_accessible: Whether all areas of the
            component are wheelchair accessible.
        person_capacity: Total number of people that component can
            contain.
        presentation: Presentation defaults for SITE ELEMENT. +V1.2.2
        facilities: Facilities available at SITE.
    """

    class Meta:
        name = "SiteElement_VersionStructure"

    accessibility_assessment: AccessibilityAssessment | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    access_modes: Sequence[AccessModeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "AccessModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    name_suffix: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "NameSuffix",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alternative_names: AlternativeNamesRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeNames",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    cross_road: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "CrossRoad",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    landmark: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Landmark",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_use: PublicUseEnumeration | None = field(
        default=None,
        metadata={
            "name": "PublicUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "all",
        },
    )
    covered: CoveredEnumeration | None = field(
        default=None,
        metadata={
            "name": "Covered",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "indoors",
        },
    )
    gated: GatedEnumeration | None = field(
        default=None,
        metadata={
            "name": "Gated",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lighting: LightingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Lighting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "wellLit",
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
    person_capacity: int | None = field(
        default=None,
        metadata={
            "name": "PersonCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    presentation: PresentationStructure | None = field(
        default=None,
        metadata={
            "name": "Presentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    facilities: SiteFacilitySetsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
