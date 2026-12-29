from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .booking_arrangements_rel_structure import BookingArrangementsRelStructure
from .booking_arrangements_structure import BookingArrangementsStructure
from .destination_display_ref import DestinationDisplayRef
from .destination_display_view import DestinationDisplayView
from .dynamic_advertisement_enumeration import DynamicAdvertisementEnumeration
from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .flexible_point_properties import FlexiblePointProperties
from .journey_pattern_headways_rel_structure import (
    JourneyPatternHeadwaysRelStructure,
)
from .journey_pattern_wait_times_rel_structure import (
    JourneyPatternWaitTimesRelStructure,
)
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .point_in_link_sequence_versioned_child_structure import (
    PointInLinkSequenceVersionedChildStructure,
)
from .request_method_type_enumeration import RequestMethodTypeEnumeration
from .scheduled_stop_point_ref import ScheduledStopPointRef
from .service_link_ref_structure import ServiceLinkRefStructure
from .side_in_direction_of_travel_enumeration import (
    SideInDirectionOfTravelEnumeration,
)
from .stop_use_enumeration import StopUseEnumeration
from .timing_link_ref_structure import TimingLinkRefStructure
from .vias_rel_structure import ViasRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPointInJourneyPatternVersionedChildStructure(
    PointInLinkSequenceVersionedChildStructure
):
    """
    Type for a STOP POINT IN JOURNEY PATTERN.

    Attributes:
        scheduled_stop_point_ref:
        onward_timing_link_ref: Onward link - used to disambiguate if
            there are multiple links from the same stop, e.g. as for
            cloverleaf route topology. If not given explicitly assume
            there is only one link that connects the two.
        is_wait_point: Whether point is a wait point.
        wait_time_or_wait_times:
        headways: Set of HEADWAYs (frequency of services) that applies
            at a (TIMING) POINT IN JOURNEY PATTERN.
        onward_service_link_ref: Link that connects this to the next
            point. Allows to disambiguate if there are multiple SERVICE
            LINKs between two SERVICE POINTs.
        for_alighting: Whether alighting is allowed at the stop. Default
            is true.
        for_boarding: Whether boarding is allowed at the stop. Default
            is true.
        alighting_side_in_direction_of_travel: On which side the vehicle
            can be alighted on this stop in the direction of travel.
            This is often not relevant. And it is difficult to define
            this from the QUAY when the direction of travel is not
            known. +v1.3.1
        boarding_side_in_direction_of_travel: On which side the vehicle
            can be boarded on this stop in the direction of travel.
            +v1.3.1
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
    """

    class Meta:
        name = "StopPointInJourneyPattern_VersionedChildStructure"

    scheduled_stop_point_ref: (
        FareScheduledStopPointRef | ScheduledStopPointRef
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
            ),
        }
    )
    onward_timing_link_ref: TimingLinkRefStructure | None = field(
        default=None,
        metadata={
            "name": "OnwardTimingLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_wait_point: bool | None = field(
        default=None,
        metadata={
            "name": "IsWaitPoint",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    wait_time_or_wait_times: (
        XmlDuration | JourneyPatternWaitTimesRelStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "WaitTime",
                    "type": XmlDuration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "waitTimes",
                    "type": JourneyPatternWaitTimesRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    headways: JourneyPatternHeadwaysRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    onward_service_link_ref: ServiceLinkRefStructure | None = field(
        default=None,
        metadata={
            "name": "OnwardServiceLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    for_alighting: bool | None = field(
        default=None,
        metadata={
            "name": "ForAlighting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    for_boarding: bool | None = field(
        default=None,
        metadata={
            "name": "ForBoarding",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    alighting_side_in_direction_of_travel: (
        SideInDirectionOfTravelEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "AlightingSideInDirectionOfTravel",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_side_in_direction_of_travel: (
        SideInDirectionOfTravelEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "BoardingSideInDirectionOfTravel",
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
