from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .arrival_structure import ArrivalStructure
from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .booking_arrangements_structure import BookingArrangementsStructure
from .departure_structure import DepartureStructure
from .destination_display_ref import DestinationDisplayRef
from .destination_display_view import DestinationDisplayView
from .dynamic_advertisement_enumeration import DynamicAdvertisementEnumeration
from .entity_in_version_structure import VersionedChildStructure
from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .flexible_point_properties import FlexiblePointProperties
from .frequency_structure import FrequencyStructure
from .multilingual_string import MultilingualString
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .onward_service_link_view import OnwardServiceLinkView
from .onward_timing_link_view import OnwardTimingLinkView
from .passenger_carrying_requirement_ref import PassengerCarryingRequirementRef
from .passenger_carrying_requirements_view import (
    PassengerCarryingRequirementsView,
)
from .point_in_journey_pattern_ref_structure import (
    PointInJourneyPatternRefStructure,
)
from .request_method_type_enumeration import RequestMethodTypeEnumeration
from .scheduled_stop_point_ref import ScheduledStopPointRef
from .scheduled_stop_point_view import ScheduledStopPointView
from .service_journey_ref import ServiceJourneyRef
from .service_link_ref_structure import ServiceLinkRefStructure
from .stop_use_enumeration import StopUseEnumeration
from .template_service_journey_ref import TemplateServiceJourneyRef
from .timing_point_status_enumeration import TimingPointStatusEnumeration
from .train_size import TrainSize
from .vehicle_equipments_rel_structure import VehicleEquipmentsRelStructure
from .vias_rel_structure import ViasRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CallVersionedChildStructure(VersionedChildStructure):
    """
    Data type for CALL.

    Attributes:
        visit_number: Count of number of visits to this stop - as per
            SIRI use. Default is 1
        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view:
        onward_timing_link_view:
        onward_service_link_ref_or_onward_service_link_view:
        timing_point_status: Nature of TIMING POINT. Default is primary.
        service_journey_ref:
        point_in_journey_pattern_ref: Point in JOURNEY PATTERN upon
            which this call is based. Can be used to obtain full
            association sets.
        arrival: Arrival at CALL.
        departure: Departure from a CALL.
        frequency: Frequency of service at CALL.
        destination_display_ref_or_destination_display_view:
        vias: Destinations that the SERVICE goes via.
        flexible_point_properties:
        change_of_destination_display: Whether DESTINATION DISPLAY
            should be updated at this point. If DESTINATION NAME value
            is different from Previous stop this is implicit.
        change_of_service_requirements: Whether Service Requirements
            Change at this point.
        notice_assignments: NOTICEs for POINT IN JOURNEY PATTERN.
        request_stop: Whether stop is a request stop for this journey.
            Default is false.
        request_method: Method to Request Stop in this particular
            service pattern; if none specified, as as per stop.
            DEPRECATED: USE BoardingRquestMethod OR
            AlightingRequestMethod INSTEAD. -v2.0
        boarding_request_method: Methods to Request Stop for boarding in
            this particular service pattern; Default is noneRequired.
            +v2.0
        alighting_request_method: Methods to Request Stop for alighting
            in this particular service pattern; Default is noneRequired.
            +v2.0
        stop_use: Nature of use of stop, e.g. access, interchange only,
            or pass through. Default is Access.
        booking_arrangements_or_booking_arrangements:
        print: Whether the stop is included in printed media. Default is
            true. +v1.1
        dynamic: When STOP POINT IN JOURNEY PATTERN is to be publicised
            in dynamic media. Default is always. +v1.1
        passenger_carrying_requirement_ref_or_passenger_carrying_requirements_view:
        train_size:
        equipments: VEHICLE EQUIPMENT available on service.
        note: Text annotation that applies to this CALL. This is for
            internal use. Customer facing should be added to footnote.
        order: Order of Call within Journey. -v2.0
        constrained:
    """

    class Meta:
        name = "Call_VersionedChildStructure"

    visit_number: int | None = field(
        default=None,
        metadata={
            "name": "VisitNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "1",
        },
    )
    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view: (
        FareScheduledStopPointRef
        | ScheduledStopPointRef
        | ScheduledStopPointView
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FareScheduledStopPointRef",
                    "type": FareScheduledStopPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ScheduledStopPointRef",
                    "type": ScheduledStopPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ScheduledStopPointView",
                    "type": ScheduledStopPointView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    onward_timing_link_view: OnwardTimingLinkView | None = field(
        default=None,
        metadata={
            "name": "OnwardTimingLinkView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    onward_service_link_ref_or_onward_service_link_view: (
        ServiceLinkRefStructure | OnwardServiceLinkView | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OnwardServiceLinkRef",
                    "type": ServiceLinkRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OnwardServiceLinkView",
                    "type": OnwardServiceLinkView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    timing_point_status: TimingPointStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "TimingPointStatus",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_journey_ref: (
        TemplateServiceJourneyRef | ServiceJourneyRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TemplateServiceJourneyRef",
                    "type": TemplateServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceJourneyRef",
                    "type": ServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    point_in_journey_pattern_ref: PointInJourneyPatternRefStructure | None = (
        field(
            default=None,
            metadata={
                "name": "PointInJourneyPatternRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    arrival: ArrivalStructure | None = field(
        default=None,
        metadata={
            "name": "Arrival",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    departure: DepartureStructure | None = field(
        default=None,
        metadata={
            "name": "Departure",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    frequency: FrequencyStructure | None = field(
        default=None,
        metadata={
            "name": "Frequency",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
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
    vias: ViasRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flexible_point_properties: FlexiblePointProperties | None = field(
        default=None,
        metadata={
            "name": "FlexiblePointProperties",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    change_of_destination_display: bool | None = field(
        default=None,
        metadata={
            "name": "ChangeOfDestinationDisplay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    change_of_service_requirements: bool | None = field(
        default=None,
        metadata={
            "name": "ChangeOfServiceRequirements",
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
    request_stop: bool | None = field(
        default=None,
        metadata={
            "name": "RequestStop",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    request_method: RequestMethodTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "RequestMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "noneRequired",
        },
    )
    boarding_request_method: Sequence[RequestMethodTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "BoardingRequestMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "noneRequired",
            "tokens": True,
        },
    )
    alighting_request_method: Sequence[RequestMethodTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "AlightingRequestMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "noneRequired",
            "tokens": True,
        },
    )
    stop_use: StopUseEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_arrangements_or_booking_arrangements: (
        BookingArrangementsRelStructure | BookingArrangementsStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bookingArrangements",
                    "type": BookingArrangementsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BookingArrangements",
                    "type": BookingArrangementsStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    print: bool | None = field(
        default=None,
        metadata={
            "name": "Print",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    dynamic: DynamicAdvertisementEnumeration | None = field(
        default=None,
        metadata={
            "name": "Dynamic",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "always",
        },
    )
    passenger_carrying_requirement_ref_or_passenger_carrying_requirements_view: (
        PassengerCarryingRequirementRef
        | PassengerCarryingRequirementsView
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "PassengerCarryingRequirementRef",
                    "type": PassengerCarryingRequirementRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerCarryingRequirementsView",
                    "type": PassengerCarryingRequirementsView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    train_size: TrainSize | None = field(
        default=None,
        metadata={
            "name": "TrainSize",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    equipments: VehicleEquipmentsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    note: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    constrained: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
