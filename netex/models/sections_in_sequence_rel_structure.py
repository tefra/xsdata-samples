from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .authority_ref import AuthorityRef
from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .common_section_point_members_rel_structure import (
    CommonSectionPointMembersRelStructure,
)
from .common_section_ref import CommonSectionRef
from .dead_run_journey_pattern_ref import DeadRunJourneyPatternRef
from .destination_display_ref import DestinationDisplayRef
from .destination_display_view import DestinationDisplayView
from .direction_ref import DirectionRef
from .direction_type import DirectionType
from .direction_view import DirectionView
from .entity_in_version_structure import DataManagedObjectStructure
from .fare_point_in_pattern_ref_structure import FarePointInPatternRefStructure
from .fare_section_ref import FareSectionRef
from .flexible_line_ref import FlexibleLineRef
from .general_section_ref import GeneralSectionRef
from .info_links_rel_structure import InfoLinksRelStructure
from .journey_pattern_headways_rel_structure import (
    JourneyPatternHeadwaysRelStructure,
)
from .journey_pattern_layovers_rel_structure import (
    JourneyPatternLayoversRelStructure,
)
from .journey_pattern_ref import JourneyPatternRef
from .journey_pattern_run_times_rel_structure import (
    JourneyPatternRunTimesRelStructure,
)
from .journey_pattern_wait_times_rel_structure import (
    JourneyPatternWaitTimesRelStructure,
)
from .line_ref import LineRef
from .line_section_ref import LineSectionRef
from .link_in_link_sequence_versioned_child_structure import (
    LinkInLinkSequenceVersionedChildStructure,
)
from .link_sequence_refs_rel_structure import LinkSequenceRefsRelStructure
from .links_in_journey_pattern_rel_structure import (
    LinksInJourneyPatternRelStructure,
)
from .links_on_section_rel_structure import LinksOnSectionRelStructure
from .multilingual_string import MultilingualString
from .name_of_class import NameOfClass
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .operational_context_ref import OperationalContextRef
from .operator_ref import OperatorRef
from .parent_common_section_ref import ParentCommonSectionRef
from .point_on_line_sections_rel_structure import (
    PointOnLineSectionsRelStructure,
)
from .points_in_journey_pattern_rel_structure import (
    PointsInJourneyPatternRelStructure,
)
from .points_on_section_rel_structure import PointsOnSectionRelStructure
from .private_code import PrivateCode
from .projections_rel_structure import ProjectionsRelStructure
from .purpose_of_grouping_ref import PurposeOfGroupingRef
from .route_ref import RouteRef
from .route_view import RouteView
from .section_ref import SectionRef
from .section_type_enumeration import SectionTypeEnumeration
from .service_journey_pattern_ref import ServiceJourneyPatternRef
from .service_pattern_ref import ServicePatternRef
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)
from .timing_pattern_ref import TimingPatternRef
from .type_of_journey_pattern_ref import TypeOfJourneyPatternRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SectionsInSequenceRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of SECTIONS in sequence.

    Attributes:
        section_in_sequence: A SECTION in SEQUENCE.
    """

    class Meta:
        name = "sectionsInSequence_RelStructure"

    section_in_sequence: Sequence[SectionInSequence] = field(
        default_factory=list,
        metadata={
            "name": "SectionInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class LinkSequenceVersionStructure(DataManagedObjectStructure):
    """
    Type for an Abstract LINK SEQUENCE.

    Attributes:
        name: Name of LINK SEQUENCE.
        short_name: Short Name of LINK SEQUENCE.
        description: Further Description of a LINKSEQUENCE.
        distance: Overall distance of LINK SEQUENCE. Can be derived from
            component LINKs.
        private_code: DEPRECATED - use privateCodes. -v2.0
        projections: PROJECTIONs of LINK SEQUENCE onto another ENTITY or
            layer.
        info_links: Hyperlinks associated with JOURNEY.
        sections_in_sequence: SECTIONS that make up route. Can be used
            as an alternative to points in sequence. POINTS and LINKS
            must be of same type as sequence, eg ROUTE, ROUTE POINT,
            ROUTE LINK
    """

    class Meta:
        name = "LinkSequence_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "Distance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    projections: ProjectionsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    info_links: InfoLinksRelStructure | None = field(
        default=None,
        metadata={
            "name": "infoLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sections_in_sequence: SectionsInSequenceRelStructure | None = field(
        default=None,
        metadata={
            "name": "sectionsInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class JourneyPatternVersionStructure(LinkSequenceVersionStructure):
    """
    Type for JOURNEY PATTERN.

    Attributes:
        route_ref_or_route_view:
        direction_type: DIRECTION of JOURNEY PATTERN. Should be same as
            for ROUTE on which PATTERN is based.
        direction_ref_or_direction_view:
        destination_display_ref_or_destination_display_view:
        type_of_journey_pattern_ref:
        operational_context_ref:
        timing_pattern_ref: Reference to a TIMING PATTERN.
        booking_arrangements: Booking Arrangements for JOURNEY PATTERN
            Points
        notice_assignments: Notices for JOURNEY PATTERN Points may be
        run_times: Ordered run times for JOURNEY PATTERN, specific to a
            TIME DEMAND TYPE.
        wait_times: WAIT TIMEs for JOURNEY PATTERN, specific to a TIME
            DEMAND TYPE.
        headways: Wait times for TIMING POINT. There may be different
            times for different time demands.
        layovers: Layovers associated with JOURNEY PATTERN.
        points_in_sequence: Sequence of points in JOURNEY PATTERN Points
            may be SCHEDULED STOP POINTs or TIMING POINTs.
        links_in_sequence: Sequence of points in JOURNEY PATTERN Points
            may be SCHEDULED STOP POINTs or TIMING POINTs.
    """

    class Meta:
        name = "JourneyPattern_VersionStructure"

    route_ref_or_route_view: RouteRef | RouteView | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RouteRef",
                    "type": RouteRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RouteView",
                    "type": RouteView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    direction_type: DirectionType | None = field(
        default=None,
        metadata={
            "name": "DirectionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    direction_ref_or_direction_view: DirectionRef | DirectionView | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "DirectionRef",
                        "type": DirectionRef,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "DirectionView",
                        "type": DirectionView,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                ),
            },
        )
    )
    destination_display_ref_or_destination_display_view: (
        DestinationDisplayRef | DestinationDisplayView | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DestinationDisplayRef",
                    "type": DestinationDisplayRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DestinationDisplayView",
                    "type": DestinationDisplayView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    type_of_journey_pattern_ref: TypeOfJourneyPatternRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operational_context_ref: OperationalContextRef | None = field(
        default=None,
        metadata={
            "name": "OperationalContextRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    timing_pattern_ref: TimingPatternRef | None = field(
        default=None,
        metadata={
            "name": "TimingPatternRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_arrangements: BookingArrangementsRelStructure | None = field(
        default=None,
        metadata={
            "name": "bookingArrangements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notice_assignments: NoticeAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "noticeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    run_times: JourneyPatternRunTimesRelStructure | None = field(
        default=None,
        metadata={
            "name": "runTimes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wait_times: JourneyPatternWaitTimesRelStructure | None = field(
        default=None,
        metadata={
            "name": "waitTimes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    headways: JourneyPatternHeadwaysRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    layovers: JourneyPatternLayoversRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    points_in_sequence: PointsInJourneyPatternRelStructure | None = field(
        default=None,
        metadata={
            "name": "pointsInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    links_in_sequence: LinksInJourneyPatternRelStructure | None = field(
        default=None,
        metadata={
            "name": "linksInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class SectionVersionStructure(LinkSequenceVersionStructure):
    """
    Type for SECTION. +v1.1.

    Attributes:
        purpose_of_grouping_ref: Reference to a PURPOSE OF GROUPING.
        used_in: LINK SEQUENCES using SECTION.
        name_of_link_class: Name of Link Class of COMMON SECTION
    """

    class Meta:
        name = "Section_VersionStructure"

    purpose_of_grouping_ref: PurposeOfGroupingRef | None = field(
        default=None,
        metadata={
            "name": "PurposeOfGroupingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    used_in: LinkSequenceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "usedIn",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name_of_link_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfLinkClass",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CommonSectionVersionStructure(SectionVersionStructure):
    """
    Type for COMMON SECTION.
    """

    class Meta:
        name = "CommonSection_VersionStructure"

    points_on_section_or_members: (
        PointsOnSectionRelStructure
        | CommonSectionPointMembersRelStructure
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "pointsOnSection",
                    "type": PointsOnSectionRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "members",
                    "type": CommonSectionPointMembersRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class GeneralSectionVersionStructure(SectionVersionStructure):
    """
    Type for GENERAL SECTION. +v1.1.

    Attributes:
        points_on_section: Ordered collection of POINTS used in the
            GENERAL SECTION.
        links_on_section: Ordered collection of LINKs used in the
            GENERAL SECTION.
    """

    class Meta:
        name = "GeneralSection_VersionStructure"

    points_on_section: PointsOnSectionRelStructure | None = field(
        default=None,
        metadata={
            "name": "pointsOnSection",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    links_on_section: LinksOnSectionRelStructure | None = field(
        default=None,
        metadata={
            "name": "linksOnSection",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class JourneyPattern(JourneyPatternVersionStructure):
    """
    An ordered list of SCHEDULED STOP POINTs and TIMING POINTs on a single
    ROUTE, describing the pattern of working for public transport vehicles.

    A JOURNEY PATTERN may pass through the same POINT more than once. The
    first point of a JOURNEY PATTERN is the origin. The last point is the
    destination.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class LineSectionVersionStructure(SectionVersionStructure):
    """
    Type for a LINE SECTION.

    Attributes:
        points_on_section_or_members:
        reverse_points_on_section_or_reverse_members:
        section_type: Nature of LINE SECTION. Default is trunK.
        line_ref:
        transport_organisation_ref:
    """

    class Meta:
        name = "LineSection_VersionStructure"

    points_on_section_or_members: (
        PointOnLineSectionsRelStructure
        | CommonSectionPointMembersRelStructure
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "pointsOnSection",
                    "type": PointOnLineSectionsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "members",
                    "type": CommonSectionPointMembersRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    reverse_points_on_section_or_reverse_members: (
        PointOnLineSectionsRelStructure
        | CommonSectionPointMembersRelStructure
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "reversePointsOnSection",
                    "type": PointOnLineSectionsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "reverseMembers",
                    "type": CommonSectionPointMembersRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    section_type: SectionTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "SectionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "trunk",
        },
    )
    line_ref: FlexibleLineRef | LineRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FlexibleLineRef",
                    "type": FlexibleLineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    transport_organisation_ref: AuthorityRef | OperatorRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AuthorityRef",
                    "type": AuthorityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class CommonSection(CommonSectionVersionStructure):
    """
    A shared set of LINKS or POINTs.

    A part of a public transport network where the ROUTEs of several
    JOURNEY PATTERNs are going in parallel and where the synchronisation of
    SERVICE JOURNEYs may be planned and controlled with respect to commonly
    used LINKs and STOP POINTs. COMMON SECTIONs are defined arbitrarily and
    need not cover the total lengths of topologically bundled sections.

    Attributes:
        id: Identifier of COMMON SECTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class FareSectionVersionStructure(GeneralSectionVersionStructure):
    """
    Type for FARE SECTION.

    Attributes:
        choice:
        from_point_in_pattern_ref: FARE POINT IN JOURNEY PATTERN at
            which FARE SECTION begins.
        to_point_in_pattern_ref: FARE POINT IN JOURNEY PATTERN at which
            FARE SECTION ends.
    """

    class Meta:
        name = "FareSection_VersionStructure"

    choice: (
        ServiceJourneyPatternRef
        | ServicePatternRef
        | DeadRunJourneyPatternRef
        | JourneyPatternRef
        | JourneyPattern
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ServiceJourneyPatternRef",
                    "type": ServiceJourneyPatternRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServicePatternRef",
                    "type": ServicePatternRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeadRunJourneyPatternRef",
                    "type": DeadRunJourneyPatternRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "JourneyPatternRef",
                    "type": JourneyPatternRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "JourneyPattern",
                    "type": JourneyPattern,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    from_point_in_pattern_ref: FarePointInPatternRefStructure | None = field(
        default=None,
        metadata={
            "name": "FromPointInPatternRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_point_in_pattern_ref: FarePointInPatternRefStructure | None = field(
        default=None,
        metadata={
            "name": "ToPointInPatternRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class GeneralSection(GeneralSectionVersionStructure):
    """
    A reusable sequence of LINKS or POINTs. +v1.1.

    Attributes:
        id: Identifier of GENERAL SECTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class LineSection(LineSectionVersionStructure):
    """
    A section of a LINE NETWORK comprising an edge between two nodes.

    Not directional.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class FareSection(FareSectionVersionStructure):
    """
    A subdivision of a JOURNEY PATTERN consisting of consecutive POINTs IN
    JOURNEY PATTERN, used to define an element of the fare structure.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class SectionInSequenceVersionedChildStructure(
    LinkInLinkSequenceVersionedChildStructure
):
    """
    Type for a SECTION IN SEQUENCE.
    """

    class Meta:
        name = "SectionInSequence_VersionedChildStructure"

    section_ref_or_general_section_ref_or_section_dummy: (
        ParentCommonSectionRef
        | CommonSectionRef
        | LineSectionRef
        | FareSectionRef
        | GeneralSectionRef
        | SectionRef
        | FareSection
        | CommonSection
        | LineSection
        | GeneralSection
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ParentCommonSectionRef",
                    "type": ParentCommonSectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CommonSectionRef",
                    "type": CommonSectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineSectionRef",
                    "type": LineSectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FareSectionRef",
                    "type": FareSectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GeneralSectionRef",
                    "type": GeneralSectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SectionRef",
                    "type": SectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FareSection",
                    "type": FareSection,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CommonSection",
                    "type": CommonSection,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineSection",
                    "type": LineSection,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GeneralSection",
                    "type": GeneralSection,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )


@dataclass(kw_only=True)
class SectionInSequence(SectionInSequenceVersionedChildStructure):
    """
    A SECTION in Sequence.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
