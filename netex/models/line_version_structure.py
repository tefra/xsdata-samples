from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .access_mode_enumeration import AccessModeEnumeration
from .accessibility_assessment import AccessibilityAssessment
from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .allowed_line_directions_rel_structure import (
    AllowedLineDirectionsRelStructure,
)
from .authority_ref import AuthorityRef
from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .contact_structure import ContactStructure
from .entity_in_version_structure import DataManagedObjectStructure
from .external_object_ref_structure import ExternalObjectRefStructure
from .group_of_lines_ref_structure import GroupOfLinesRefStructure
from .info_links_rel_structure import InfoLinksRelStructure
from .line_type_enumeration import LineTypeEnumeration
from .mode_refs_rel_structure import ModeRefsRelStructure
from .multilingual_string import MultilingualString
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .operational_context_ref import OperationalContextRef
from .operator_ref import OperatorRef
from .payment_method_enumeration import PaymentMethodEnumeration
from .presentation_structure import PresentationStructure
from .print_presentation_structure import PrintPresentationStructure
from .private_code import PrivateCode
from .public_code_structure import PublicCodeStructure
from .purchase_moment_enumeration import PurchaseMomentEnumeration
from .route_refs_rel_structure import RouteRefsRelStructure
from .service_facility_sets_rel_structure import (
    ServiceFacilitySetsRelStructure,
)
from .transport_organisation_refs_rel_structure import (
    TransportOrganisationRefsRelStructure,
)
from .transport_submode import TransportSubmode
from .type_of_line_ref import TypeOfLineRef
from .type_of_payment_method_value_structure import (
    TypeOfPaymentMethodValueStructure,
)
from .type_of_product_category_ref import TypeOfProductCategoryRef
from .type_of_service_ref import TypeOfServiceRef
from .user_type_enumeration import UserTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LineVersionStructure(DataManagedObjectStructure):
    """
    Type for a LINE.

    Attributes:
        name: Name of LINE.
        short_name: Short name of LINE.
        description: Description of LINE.
        transport_mode: PT MODE of LINE.
        transport_submode:
        url: Web link for LINE.
        public_code: Public identifier of a LINE.
        private_code: DEPRECATED - use privateCodes. -v2.0
        external_line_ref: An alternative code that uniquely identifies
            the LINE specifically for use in AVMS systems. For VDV
            compatibility. DEPRECATED - use privateCodes -v2.0
        authority_ref: A line should always have an AUTHORITY, even when
            the information is provided in a ResponsibilitySet.
        operator_ref: An OPERATOR should be set, even when the same as
            the AUTHORITY. In some cases OPERATOR or AUTHORITY are
            managed through a ResponsibilitySet. However, for
            compatibility OperatorRef and AuthorityRef still should be
            filled in. +v2.0
        additional_operators: Additional OPERATORs for LINE.
        other_modes: Additional transport MODEs for LINE.
        operational_context_ref:
        line_type: Classification of LINE, including flexible options.
            +v2.0.
        type_of_line_ref:
        external_product_category_ref: A default product classification
            for all journeys of the line for use in AVMS systems. For
            VDV compatibility. +v1.1. DEPRECATED - use privateCodes
            -v2.0
        type_of_product_category_ref:
        type_of_service_ref:
        access_modes: List of ACCESS MODEs that are allowed for this
            line. If not specified means all the usual ones for classic
            public transport. Can be used for example to indicate in
            vehicle only access. +v2.0
        restricted_line: Whether the LINE is restricted to special
            groups of passengers and not open to the general public, or
            restricted by the access modes supported. Default is false.
            +v2.0
        user_types: If only specific user types are allowed on the LINE,
            they can be indicated in this list. +v2.0
        monitored: Whether real-time data is normally available for
            LINE.
        routes: Routes that follow the LINE.
        represented_by_group_ref: GROUPS OF LINEs that can be used to
            represent LINE.
        presentation: Presentation values to use when rendering LINE,
            such as a colour.
        alternative_presentation: Alternative Presentation values to use
            when rendering LINE, such as a colour.
        printed_presentation: Presentation values to use in printed
            material for LINE, such as a colour. +v1.1
        payment_methods: Payment Methods allowed on LINE. +v1.1
        types_of_payment_method: TYPES OF PAYMENT METHOD allowed on
            LINE. +v1.1
        purchase_moment: PURCHASE MOMENT types allowed on LINE. +v1.1
        contact_details: CantactDetails for Line +V1.1
        accessibility_assessment:
        allowed_directions: Allowed directions for routes of LINE.
        facilities: FACILITies available associated with LINE. It is
            always recommended to also model accessibility relevant
            things as equipment on the VEHICLE and physical elements, if
            real-time information is needed.
        notice_assignments: NOTICES assigned to LINE.
        document_links: Timetable documents associated with the LINE,
            e.g pdf files
        booking_arrangements: Set of possible Booking Arrangements for
            this LINE. +v2.0
    """

    class Meta:
        name = "Line_VersionStructure"

    name: MultilingualString = field(
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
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
    transport_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "TransportMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_submode: TransportSubmode | None = field(
        default=None,
        metadata={
            "name": "TransportSubmode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    url: str | None = field(
        default=None,
        metadata={
            "name": "Url",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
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
    external_line_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalLineRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    authority_ref: AuthorityRef | None = field(
        default=None,
        metadata={
            "name": "AuthorityRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operator_ref: OperatorRef | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    additional_operators: TransportOrganisationRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "additionalOperators",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    other_modes: ModeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "otherModes",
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
    line_type: LineTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "LineType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_line_ref: TypeOfLineRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfLineRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    external_product_category_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_product_category_ref: TypeOfProductCategoryRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_service_ref: TypeOfServiceRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfServiceRef",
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
    restricted_line: bool | None = field(
        default=None,
        metadata={
            "name": "RestrictedLine",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    user_types: Sequence[UserTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "UserTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    routes: RouteRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    represented_by_group_ref: GroupOfLinesRefStructure | None = field(
        default=None,
        metadata={
            "name": "RepresentedByGroupRef",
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
    alternative_presentation: PresentationStructure | None = field(
        default=None,
        metadata={
            "name": "AlternativePresentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    printed_presentation: PrintPresentationStructure | None = field(
        default=None,
        metadata={
            "name": "PrintedPresentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_methods: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PaymentMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    types_of_payment_method: TypeOfPaymentMethodValueStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfPaymentMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    purchase_moment: Sequence[PurchaseMomentEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PurchaseMoment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    contact_details: ContactStructure | None = field(
        default=None,
        metadata={
            "name": "ContactDetails",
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
    allowed_directions: AllowedLineDirectionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "allowedDirections",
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
    notice_assignments: NoticeAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "noticeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    document_links: InfoLinksRelStructure | None = field(
        default=None,
        metadata={
            "name": "documentLinks",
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
