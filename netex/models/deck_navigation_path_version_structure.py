from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .access_feature_enumeration import AccessFeatureEnumeration
from .access_mode_enumeration import AccessModeEnumeration
from .access_summaries_rel_structure import AccessSummariesRelStructure
from .accessibility_assessment import AccessibilityAssessment
from .covered_enumeration import CoveredEnumeration
from .deck_navigation_path_type_enumeration import (
    DeckNavigationPathTypeEnumeration,
)
from .deck_path_link_end_structure import DeckPathLinkEndStructure
from .deck_places_in_sequence_rel_structure import (
    DeckPlacesInSequenceRelStructure,
)
from .gated_enumeration import GatedEnumeration
from .generic_navigation_path_version_structure import (
    GenericNavigationPathVersionStructure,
)
from .lighting_enumeration import LightingEnumeration
from .path_links_in_sequence_rel_structure import (
    PathLinksInSequenceRelStructure,
)
from .presentation_structure import PresentationStructure
from .public_use_enumeration import PublicUseEnumeration
from .service_facility_sets_rel_structure import (
    ServiceFacilitySetsRelStructure,
)
from .transfer_duration_structure import TransferDurationStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckNavigationPathVersionStructure(
    GenericNavigationPathVersionStructure
):
    """
    Type for DECK NAVIGATION PATH.

    Attributes:
        from_value: Origin end of DECK NAVIGATION path. Only needed if
            detailed PATH LINKs are not given.
        to: Destination end of DECK NAVIGATION PATH. Only needed if
            detailed PATH LINKs not given.
        accessibility_assessment:
        access_modes: MODEs of access which may used at associated
            place, e.g. foot access, bicycle access.
        summaries: Summaries of access features encountered in path.
        transfer_duration: Total time needed to navigate path (May be
            derived from links).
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
        presentation: Presentation defaults for DECK ELEMENT. +V2.0
        facilities: Facilities available at SITE.
        access_feature_list: Classification of Overall Accessibility of
            NAVIGATION PATH.
        deck_navigation_type: Classification of DECK NAVIGATION..
        deck_places_in_sequence: Ordered collection of References to
            STOP PLACE spaces Use for a branch path.
        path_links_in_sequence: Ordered collection of References to PATH
            LINKs.
    """

    class Meta:
        name = "DeckNavigationPath_VersionStructure"

    from_value: DeckPathLinkEndStructure | None = field(
        default=None,
        metadata={
            "name": "From",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to: DeckPathLinkEndStructure | None = field(
        default=None,
        metadata={
            "name": "To",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
    access_modes: Sequence[AccessModeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "AccessModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    summaries: AccessSummariesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transfer_duration: TransferDurationStructure | None = field(
        default=None,
        metadata={
            "name": "TransferDuration",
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
    facilities: ServiceFacilitySetsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    access_feature_list: Sequence[AccessFeatureEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "AccessFeatureList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    deck_navigation_type: DeckNavigationPathTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "DeckNavigationType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_places_in_sequence: DeckPlacesInSequenceRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckPlacesInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    path_links_in_sequence: PathLinksInSequenceRelStructure | None = field(
        default=None,
        metadata={
            "name": "pathLinksInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
