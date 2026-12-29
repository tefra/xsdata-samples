from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .activation_point_ref import ActivationPointRef
from .beacon_point_ref import BeaconPointRef
from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .booking_arrangements_structure import BookingArrangementsStructure
from .border_point_ref import BorderPointRef
from .dead_run_call_part_structure import DeadRunCallPartStructure
from .destination_display_ref import DestinationDisplayRef
from .destination_display_view import DestinationDisplayView
from .dynamic_advertisement_enumeration import DynamicAdvertisementEnumeration
from .entity_in_version_structure import VersionedChildStructure
from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .flexible_point_properties import FlexiblePointProperties
from .garage_point_ref import GaragePointRef
from .multilingual_string import MultilingualString
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .parking_point_ref import ParkingPointRef
from .point_in_journey_pattern_ref_structure import (
    PointInJourneyPatternRefStructure,
)
from .point_ref import PointRef
from .railway_point_ref import RailwayPointRef
from .relief_point_ref import ReliefPointRef
from .request_method_type_enumeration import RequestMethodTypeEnumeration
from .road_point_ref import RoadPointRef
from .route_point_ref import RoutePointRef
from .scheduled_stop_point_ref import ScheduledStopPointRef
from .scheduled_stop_point_view import ScheduledStopPointView
from .stop_use_enumeration import StopUseEnumeration
from .timing_point_ref import TimingPointRef
from .traffic_control_point_ref import TrafficControlPointRef
from .vehicle_meeting_point_ref import VehicleMeetingPointRef
from .vias_rel_structure import ViasRelStructure
from .wire_point_ref import WirePointRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeadRunCallVersionedChildStructure(VersionedChildStructure):
    """
    Data type for DEAD RUN CALL.

    Attributes:
        choice:
        point_in_journey_pattern_ref: Point in JOURNEY PATTERN upon
            which this DEAD RUN CALL is based. Can be used to obtain
            full association sets.
        arrival: Arrival at DEAD RUN CALL.
        departure: Departure from a DEAD RUN CALL.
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
        note: Text annotation that applies to this DEAD RUN CALL. This
            is for internal use. Customer facing should be added to
            footnote.
        order: Order of DEAD RUN CALL within Journey. -v2.0
    """

    class Meta:
        name = "DeadRunCall_VersionedChildStructure"

    choice: (
        VehicleMeetingPointRef
        | WirePointRef
        | RoadPointRef
        | RailwayPointRef
        | TrafficControlPointRef
        | BeaconPointRef
        | ActivationPointRef
        | BorderPointRef
        | FareScheduledStopPointRef
        | ScheduledStopPointRef
        | GaragePointRef
        | ParkingPointRef
        | ReliefPointRef
        | TimingPointRef
        | RoutePointRef
        | PointRef
        | ScheduledStopPointView
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VehicleMeetingPointRef",
                    "type": VehicleMeetingPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "WirePointRef",
                    "type": WirePointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RoadPointRef",
                    "type": RoadPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RailwayPointRef",
                    "type": RailwayPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrafficControlPointRef",
                    "type": TrafficControlPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BeaconPointRef",
                    "type": BeaconPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ActivationPointRef",
                    "type": ActivationPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BorderPointRef",
                    "type": BorderPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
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
                    "name": "GaragePointRef",
                    "type": GaragePointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ParkingPointRef",
                    "type": ParkingPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ReliefPointRef",
                    "type": ReliefPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TimingPointRef",
                    "type": TimingPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RoutePointRef",
                    "type": RoutePointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PointRef",
                    "type": PointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ScheduledStopPointView",
                    "type": ScheduledStopPointView,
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
    arrival: DeadRunCallPartStructure | None = field(
        default=None,
        metadata={
            "name": "Arrival",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    departure: DeadRunCallPartStructure | None = field(
        default=None,
        metadata={
            "name": "Departure",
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
