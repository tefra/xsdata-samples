from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .access_feature_enumeration import AccessFeatureEnumeration
from .accessibility_assessment import AccessibilityAssessment
from .accessibility_assessment_ref import AccessibilityAssessmentRef
from .border_type_enumeration import BorderTypeEnumeration
from .check_constraints_rel_structure import CheckConstraintsRelStructure
from .class_of_use_ref import ClassOfUseRef
from .covered_enumeration import CoveredEnumeration
from .deck_level_ref import DeckLevelRef
from .deck_path_link_end_structure import DeckPathLinkEndStructure
from .deck_ref import DeckRef
from .equipment_places_rel_structure import EquipmentPlacesRelStructure
from .fare_class import FareClass
from .flooring_status_enumeration import FlooringStatusEnumeration
from .flooring_type_enumeration import FlooringTypeEnumeration
from .gated_enumeration import GatedEnumeration
from .generic_path_link_version_structure import (
    GenericPathLinkVersionStructure,
)
from .gradient_enumeration import GradientEnumeration
from .lighting_enumeration import LightingEnumeration
from .local_services_rel_structure import LocalServicesRelStructure
from .multilingual_string import MultilingualString
from .passage_type_enumeration import PassageTypeEnumeration
from .path_direction_enumeration import PathDirectionEnumeration
from .place_equipments_rel_structure import PlaceEquipmentsRelStructure
from .public_use_enumeration import PublicUseEnumeration
from .tactile_guiding_strip_status_enumeration import (
    TactileGuidingStripStatusEnumeration,
)
from .tactile_warning_strip_enumeration import TactileWarningStripEnumeration
from .tilt_type_enumeration import TiltTypeEnumeration
from .transfer_duration_structure import TransferDurationStructure
from .transition_enumeration import TransitionEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathLinkVersionStructure(GenericPathLinkVersionStructure):
    """
    Type for a DECK PATH LINK.

    Attributes:
        description: Description of PATH LINK.
        accessibility_assessment_ref_or_accessibility_assessment:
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
        towards: Direction heading to show for PATH LINK when travelling
            in its FROM / TO sense.
        back: Direction heading to show for PATH LINK when travelling in
            its TO / FROM sense.
        number_of_steps: Number of steps to take PATH LINK.
        minimum_height: Minimum Height of PATH LINK. +v1.1
        minimum_width: Minimum Width of PATH LINK. +v1.1
        allowed_use: Allowed direction of use: one way or two way.
            Default is two way.
        transition: Whether PATH LINK is up down or level in from to
            direction.
        gradient: Maximum gradient in degrees (in the direction of the
            PATH LINK way). +v1.1
        gradient_type: Coded value of the maximum gradient.+v1.1
        tilt_angle: Maximum Tilt angle in degrees between -20 and 20 (in
            the direction of the PATH LINK way). +v1.1
        tilt_type: Coded value of the maximum tilt. See allowed values.
            +v1.1
        access_feature_type: Type of physical feature of PATH LINK.
        passage_type: Type of passage feature of PATH LINK.
        flooring_type: Type of flooring of the walking surface. +v1.1
        flooring_status: Status of the flooring. +v2.0
        right_side_border: Type of border on the right side (in the
            direction of the PATH LINK).
        left_side_border: Type of border on the left side (in the
            direction of the PATH LINK). +v1.1
        tactile_warning_strip: Nature of the tactile warning strips (in
            the direction of the PATH LINK). +v1.1
        tactile_warning_strip_contrast: Indicates whether the color of
            the possible warning strip is sufficiently contrasted with
            the color of the floor. +v2.0
        tactile_guiding_strip: Indicates whether there are guiding
            strips. +v1.1
        tactile_guiding_strip_status: Provides additional details on
            possible guiding strip. +v2.0
        maximum_flow_per_minute: Maximum number of passengers who can
            traverse PATH LINK per minute.
        transfer_duration: Timings for the transfer.
        deck_ref:
        deck_level_ref:
        fare_class:
        class_of_use_ref:
        check_constraints: Impediments to navigation from processes or
            barriers. For example security, check in etc.
        equipment_places: EQUIPMENT PLACEs within SITE COMPONENT.
        place_equipments: Items of fixed EQUIPMENT that may be located
            in places within the SITE ELEMENT.
        local_services: LOCAL SERVICEs that may be located in PLACEs
            within the SITE ELEMENT.
        label: Additional public label for the DECK PATH LINK
        from_onboard_space: Start point of DECK PATH LINK.
        to_onboard_space: Start point of DECK PATH LINK.
    """

    class Meta:
        name = "DeckPathLink_VersionStructure"

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accessibility_assessment_ref_or_accessibility_assessment: (
        AccessibilityAssessmentRef | AccessibilityAssessment | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AccessibilityAssessmentRef",
                    "type": AccessibilityAssessmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AccessibilityAssessment",
                    "type": AccessibilityAssessment,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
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
    towards: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Towards",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    back: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Back",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_steps: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfSteps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    allowed_use: PathDirectionEnumeration | None = field(
        default=None,
        metadata={
            "name": "AllowedUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transition: TransitionEnumeration | None = field(
        default=None,
        metadata={
            "name": "Transition",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gradient: int | None = field(
        default=None,
        metadata={
            "name": "Gradient",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gradient_type: GradientEnumeration | None = field(
        default=None,
        metadata={
            "name": "GradientType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tilt_angle: int | None = field(
        default=None,
        metadata={
            "name": "TiltAngle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tilt_type: TiltTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "TiltType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    access_feature_type: AccessFeatureEnumeration | None = field(
        default=None,
        metadata={
            "name": "AccessFeatureType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passage_type: PassageTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PassageType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flooring_type: FlooringTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FlooringType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flooring_status: FlooringStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "FlooringStatus",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    right_side_border: BorderTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "RightSideBorder",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    left_side_border: BorderTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "LeftSideBorder",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_warning_strip: TactileWarningStripEnumeration | None = field(
        default=None,
        metadata={
            "name": "TactileWarningStrip",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_warning_strip_contrast: bool | None = field(
        default=None,
        metadata={
            "name": "TactileWarningStripContrast",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    tactile_guiding_strip: bool | None = field(
        default=None,
        metadata={
            "name": "TactileGuidingStrip",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_guiding_strip_status: (
        TactileGuidingStripStatusEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "TactileGuidingStripStatus",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "goodAndContrasted",
        },
    )
    maximum_flow_per_minute: int | None = field(
        default=None,
        metadata={
            "name": "MaximumFlowPerMinute",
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
    deck_ref: DeckRef | None = field(
        default=None,
        metadata={
            "name": "DeckRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
    fare_class: FareClass | None = field(
        default=None,
        metadata={
            "name": "FareClass",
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
    check_constraints: CheckConstraintsRelStructure | None = field(
        default=None,
        metadata={
            "name": "checkConstraints",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    equipment_places: EquipmentPlacesRelStructure | None = field(
        default=None,
        metadata={
            "name": "equipmentPlaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    place_equipments: PlaceEquipmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "placeEquipments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    local_services: LocalServicesRelStructure | None = field(
        default=None,
        metadata={
            "name": "localServices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_onboard_space: DeckPathLinkEndStructure = field(
        metadata={
            "name": "FromOnboardSpace",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_onboard_space: DeckPathLinkEndStructure = field(
        metadata={
            "name": "ToOnboardSpace",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
