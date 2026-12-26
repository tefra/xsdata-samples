from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.actual_arrival_time import ActualArrivalTime
from siri.models.actual_departure_time import ActualDepartureTime
from siri.models.affected_interchange_structure import (
    AffectedInterchangeStructure,
)
from siri.models.affected_stop_point_structure import (
    AffectedStopPointStructure,
)
from siri.models.aimed_arrival_time import AimedArrivalTime
from siri.models.aimed_departure_time import AimedDepartureTime
from siri.models.aimed_headway_interval import AimedHeadwayInterval
from siri.models.arrival_boarding_activity import ArrivalBoardingActivity
from siri.models.arrival_platform_name import ArrivalPlatformName
from siri.models.arrival_status import ArrivalStatus
from siri.models.departure_boarding_activity import DepartureBoardingActivity
from siri.models.departure_platform_name import DeparturePlatformName
from siri.models.departure_status import DepartureStatus
from siri.models.expected_arrival_time import ExpectedArrivalTime
from siri.models.expected_departure_time import ExpectedDepartureTime
from siri.models.expected_headway_interval import ExpectedHeadwayInterval
from siri.models.location_structure import LocationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.route_point_type_enumeration import RoutePointTypeEnumeration
from siri.models.timing_point import TimingPoint
from siri.models.vehicle_at_stop import VehicleAtStop

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedCallStructure(AffectedStopPointStructure):
    """
    Type for information about a CALL affected by an SITUATION.

    :ivar order: Order of visit to stop within JOURNEY PATTERN of
        journey.
    :ivar call_condition: Status of CALL TPEG 13_6
    :ivar vehicle_at_stop:
    :ivar vehicle_location_at_stop: Exact location that VEHICLE will
        take up / or has taken at STOP POINT.
    :ivar timing_point:
    :ivar boarding_stretch: Whether this is a Hail and Ride Stop.
        Default is 'false'.
    :ivar request_stop: Whether Vehicle stops only if requested
        explicitly by passenger. Default is 'false'.
    :ivar origin_display: Origin to show for the VEHICLE at the specific
        stop (vehicle signage), if different to the Origin Name for the
        full journey. (since SIRI 2.0)
    :ivar destination_display: Destination to show for the VEHICLE at
        the specific stop (vehicle signage), if different to the
        Destination Name for the full journey.
    :ivar aimed_arrival_time:
    :ivar actual_arrival_time_or_expected_arrival_time:
    :ivar arrival_status:
    :ivar arrival_platform_name:
    :ivar arrival_boarding_activity:
    :ivar aimed_departure_time:
    :ivar actual_departure_time_or_expected_departure_time:
    :ivar departure_status:
    :ivar departure_platform_name:
    :ivar departure_boarding_activity:
    :ivar aimed_headway_interval:
    :ivar expected_headway_interval:
    :ivar affected_interchanges:
    """

    order: int | None = field(
        default=None,
        metadata={
            "name": "Order",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    call_condition: list[RoutePointTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "CallCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_at_stop: VehicleAtStop | None = field(
        default=None,
        metadata={
            "name": "VehicleAtStop",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_location_at_stop: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "VehicleLocationAtStop",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    timing_point: TimingPoint | None = field(
        default=None,
        metadata={
            "name": "TimingPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    boarding_stretch: bool | None = field(
        default=None,
        metadata={
            "name": "BoardingStretch",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    request_stop: bool | None = field(
        default=None,
        metadata={
            "name": "RequestStop",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    origin_display: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "OriginDisplay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_display: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DestinationDisplay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_arrival_time: AimedArrivalTime | None = field(
        default=None,
        metadata={
            "name": "AimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    actual_arrival_time_or_expected_arrival_time: (
        ActualArrivalTime | ExpectedArrivalTime | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ActualArrivalTime",
                    "type": ActualArrivalTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedArrivalTime",
                    "type": ExpectedArrivalTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    arrival_status: ArrivalStatus | None = field(
        default=None,
        metadata={
            "name": "ArrivalStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_platform_name: list[ArrivalPlatformName] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalPlatformName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_boarding_activity: ArrivalBoardingActivity | None = field(
        default=None,
        metadata={
            "name": "ArrivalBoardingActivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_departure_time: AimedDepartureTime | None = field(
        default=None,
        metadata={
            "name": "AimedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    actual_departure_time_or_expected_departure_time: (
        ActualDepartureTime | ExpectedDepartureTime | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ActualDepartureTime",
                    "type": ActualDepartureTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedDepartureTime",
                    "type": ExpectedDepartureTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    departure_status: DepartureStatus | None = field(
        default=None,
        metadata={
            "name": "DepartureStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_platform_name: list[DeparturePlatformName] = field(
        default_factory=list,
        metadata={
            "name": "DeparturePlatformName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_boarding_activity: DepartureBoardingActivity | None = field(
        default=None,
        metadata={
            "name": "DepartureBoardingActivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_headway_interval: AimedHeadwayInterval | None = field(
        default=None,
        metadata={
            "name": "AimedHeadwayInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_headway_interval: ExpectedHeadwayInterval | None = field(
        default=None,
        metadata={
            "name": "ExpectedHeadwayInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_interchanges: (
        AffectedCallStructure.AffectedInterchanges | None
    ) = field(
        default=None,
        metadata={
            "name": "AffectedInterchanges",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class AffectedInterchanges:
        affected_interchange: list[AffectedInterchangeStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedInterchange",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
