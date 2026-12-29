from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .accessibility_assessment import AccessibilityAssessment
from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .common_version_frame_structure import CommonVersionFrameStructure
from .compound_train_ref import CompoundTrainRef
from .contained_availability_conditions_rel_structure import (
    ContainedAvailabilityConditionsRelStructure,
)
from .coupled_journeys_in_frame_rel_structure import (
    CoupledJourneysInFrameRelStructure,
)
from .deck_plan_assignments_rel_structure import (
    DeckPlanAssignmentsRelStructure,
)
from .default_interchanges_in_frame_rel_structure import (
    DefaultInterchangesInFrameRelStructure,
)
from .flexible_service_properties_in_frame_rel_structure import (
    FlexibleServicePropertiesInFrameRelStructure,
)
from .frequency_groups_in_frame_rel_structure import (
    FrequencyGroupsInFrameRelStructure,
)
from .group_of_links_in_frame_rel_structure import (
    GroupOfLinksInFrameRelStructure,
)
from .groups_of_services_in_frame_rel_structure import (
    GroupsOfServicesInFrameRelStructure,
)
from .interchange_rules_in_frame_rel_structure import (
    InterchangeRulesInFrameRelStructure,
)
from .journey_accounting_ref import JourneyAccountingRef
from .journey_accountings_in_frame_rel_structure import (
    JourneyAccountingsInFrameRelStructure,
)
from .journey_interchanges_in_frame_rel_structure import (
    JourneyInterchangesInFrameRelStructure,
)
from .journey_meetings_in_frame_rel_structure import (
    JourneyMeetingsInFrameRelStructure,
)
from .journey_part_couples_in_frame_rel_structure import (
    JourneyPartCouplesInFrameRelStructure,
)
from .journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from .line_view import LineView
from .network_view import NetworkView
from .notice_assignments_in_frame_rel_structure import (
    NoticeAssignmentsInFrameRelStructure,
)
from .notices_in_frame_rel_structure import NoticesInFrameRelStructure
from .occupancy_view_in_frame_rel_structure import (
    OccupancyViewInFrameRelStructure,
)
from .operator_view import OperatorView
from .powered_train_ref import PoweredTrainRef
from .restricted_service_facility_sets_in_frame_rel_structure import (
    RestrictedServiceFacilitySetsInFrameRelStructure,
)
from .service_calendar_frame_ref import ServiceCalendarFrameRef
from .service_facility_sets_in_frame_rel_structure import (
    ServiceFacilitySetsInFrameRelStructure,
)
from .simple_vehicle_type_ref import SimpleVehicleTypeRef
from .time_demand_type_assignments_in_frame_rel_structure import (
    TimeDemandTypeAssignmentsInFrameRelStructure,
)
from .time_demand_types_in_frame_rel_structure import (
    TimeDemandTypesInFrameRelStructure,
)
from .train_numbers_in_frame_rel_structure import (
    TrainNumbersInFrameRelStructure,
)
from .train_ref import TrainRef
from .transport_type_ref import TransportTypeRef
from .types_of_service_in_frame_rel_structure import (
    TypesOfServiceInFrameRelStructure,
)
from .unpowered_train_ref import UnpoweredTrainRef
from .vehicle_journey_stop_assignments_in_frame_rel_structure import (
    VehicleJourneyStopAssignmentsInFrameRelStructure,
)
from .vehicle_type_ref import VehicleTypeRef
from .vehicle_types_in_frame_rel_structure import (
    VehicleTypesInFrameRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimetableVersionFrameStructure(CommonVersionFrameStructure):
    """
    Type for TIMETABLE FRAME.

    Attributes:
        vehicle_modes: PT MODEs of VEHICLE JOURNEYs in timetable.
        headway_service: Whether this is a Headway SERVICE, that is, one
            shown as operating at a prescribed interval rather than to a
            fixed timetable.
        monitored: Whether VEHICLE JOURNEYs of line are normally
            monitored. Provides a default value for the Monitored
            element on individual journeys of the timetable.
        network_view:
        line_view:
        operator_view:
        service_calendar_frame_ref:
        default_mode: Default PT MODE to use on JOURNEYs in TIMETABLE.
        journey_accounting_ref:
        booking_times: When bookings can be made for a SERVICE.
        accessibility_assessment:
        transport_type_ref_or_vehicle_type_ref_or_train_ref:
        time_demand_types: TIME DEMAND TYPEs in frame.
        time_demand_type_assignments: TIME DEMAND TYPE ASSIGNMENTs in
            frame.
        timing_link_groups: TIMING LINK GROUPs in frame.
        vehicle_journeys: VEHICLE JOURNEYs in frame.
        frequency_groups: FREQUENCY GROUPs In frame. Can be used to
            template VEHICLE JOURNEYs.
        groups_of_services: Groupings of Journeys in frame. Can be used
            to define inbound and outbound beds for a matrix
            presentation of the JOURNEYs in the TIMETABLE.
        train_numbers: TRAIN NUMBERs in frame.
        journey_part_couples: JOURNEY COUPLINGs in frame.
        coupled_journeys: COUPLED JOURNEYs in frame.
        service_facility_sets: SERVICE FACILITies in frame.
        restricted_service_facility_sets: Restricted SERVICE FACILITies
            in frame. +v2.0
        deck_plan_assignments: DECK PLAN ASSIGNMENTs in frame.
        types_of_service: TYPEs of SERVICE in frame.
        flexible_service_properties: FLEXIBLE SERVICE PROPERTIES in
            frame.
        vehicle_journey_stop_assignments: VEHICLE JOURNEY STOP
            ASSIGNMENTs in frame.
        notices: NOTICEs in frame.
        notice_assignments: NOTICE ASSIGNMENTs in frame.
        journey_meetings: JOURNEY MEETINGs in frame.
        journey_interchanges: INTERCHANGES in frame.
        default_interchanges: DEFAULT INTERCHANGES in frame.
        interchange_rules: INTERCHANGE RULEs in frame.
        vehicle_types: VEHICLE TYPEs in frame.
        journey_accountings: Default JOURNEY ACCOUNTING values for
            JOURNEYs in frame.
        occupancies: OCCUPANCYs in frame.
    """

    class Meta:
        name = "Timetable_VersionFrameStructure"

    vehicle_modes: Sequence[AllPublicTransportModesEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    headway_service: bool | None = field(
        default=None,
        metadata={
            "name": "HeadwayService",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    network_view: NetworkView | None = field(
        default=None,
        metadata={
            "name": "NetworkView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    line_view: LineView | None = field(
        default=None,
        metadata={
            "name": "LineView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operator_view: OperatorView | None = field(
        default=None,
        metadata={
            "name": "OperatorView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_calendar_frame_ref: ServiceCalendarFrameRef | None = field(
        default=None,
        metadata={
            "name": "ServiceCalendarFrameRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    default_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "DefaultMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_accounting_ref: JourneyAccountingRef | None = field(
        default=None,
        metadata={
            "name": "JourneyAccountingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_times: ContainedAvailabilityConditionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "bookingTimes",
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
    transport_type_ref_or_vehicle_type_ref_or_train_ref: (
        SimpleVehicleTypeRef
        | CompoundTrainRef
        | UnpoweredTrainRef
        | PoweredTrainRef
        | TrainRef
        | VehicleTypeRef
        | TransportTypeRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SimpleVehicleTypeRef",
                    "type": SimpleVehicleTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CompoundTrainRef",
                    "type": CompoundTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "UnpoweredTrainRef",
                    "type": UnpoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PoweredTrainRef",
                    "type": PoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleTypeRef",
                    "type": VehicleTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TransportTypeRef",
                    "type": TransportTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    time_demand_types: TimeDemandTypesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "timeDemandTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    time_demand_type_assignments: (
        TimeDemandTypeAssignmentsInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "timeDemandTypeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    timing_link_groups: GroupOfLinksInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "timingLinkGroups",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_journeys: JourneysInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleJourneys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    frequency_groups: FrequencyGroupsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "frequencyGroups",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    groups_of_services: GroupsOfServicesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "groupsOfServices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    train_numbers: TrainNumbersInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "trainNumbers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_part_couples: JourneyPartCouplesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "journeyPartCouples",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    coupled_journeys: CoupledJourneysInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "coupledJourneys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_facility_sets: ServiceFacilitySetsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "serviceFacilitySets",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    restricted_service_facility_sets: (
        RestrictedServiceFacilitySetsInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "restrictedServiceFacilitySets",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_plan_assignments: DeckPlanAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckPlanAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    types_of_service: TypesOfServiceInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfService",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flexible_service_properties: (
        FlexibleServicePropertiesInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "flexibleServiceProperties",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_journey_stop_assignments: (
        VehicleJourneyStopAssignmentsInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "vehicleJourneyStopAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notices: NoticesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notice_assignments: NoticeAssignmentsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "noticeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_meetings: JourneyMeetingsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "journeyMeetings",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_interchanges: JourneyInterchangesInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "journeyInterchanges",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    default_interchanges: DefaultInterchangesInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "defaultInterchanges",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    interchange_rules: InterchangeRulesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "interchangeRules",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_types: VehicleTypesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_accountings: JourneyAccountingsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "journeyAccountings",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    occupancies: OccupancyViewInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
