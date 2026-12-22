from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_monitored_call_structure import (
    AbstractMonitoredCallStructure,
)
from siri.models.aimed_arrival_time import AimedArrivalTime
from siri.models.aimed_departure_time import AimedDepartureTime
from siri.models.aimed_headway_interval import AimedHeadwayInterval
from siri.models.aimed_latest_passenger_access_time import (
    AimedLatestPassengerAccessTime,
)
from siri.models.arrival_boarding_activity import ArrivalBoardingActivity
from siri.models.arrival_cancellation_reason import ArrivalCancellationReason
from siri.models.arrival_formation_assignment import ArrivalFormationAssignment
from siri.models.arrival_operator_refs import ArrivalOperatorRefs
from siri.models.arrival_orientation_relative_to_quay import (
    ArrivalOrientationRelativeToQuay,
)
from siri.models.arrival_platform_name import ArrivalPlatformName
from siri.models.arrival_proximity_text import ArrivalProximityText
from siri.models.arrival_status import ArrivalStatus
from siri.models.departure_boarding_activity import DepartureBoardingActivity
from siri.models.departure_cancellation_reason import (
    DepartureCancellationReason,
)
from siri.models.departure_formation_assignment import (
    DepartureFormationAssignment,
)
from siri.models.departure_operator_refs import DepartureOperatorRefs
from siri.models.departure_orientation_relative_to_quay import (
    DepartureOrientationRelativeToQuay,
)
from siri.models.departure_platform_name import DeparturePlatformName
from siri.models.departure_proximity_text import DepartureProximityText
from siri.models.departure_status import DepartureStatus
from siri.models.empty_type import EmptyType
from siri.models.expected_arrival_time import ExpectedArrivalTime
from siri.models.expected_departure_capacities import (
    ExpectedDepartureCapacities,
)
from siri.models.expected_departure_occupancy import ExpectedDepartureOccupancy
from siri.models.expected_departure_time import ExpectedDepartureTime
from siri.models.expected_headway_interval import ExpectedHeadwayInterval
from siri.models.expected_latest_passenger_access_time import (
    ExpectedLatestPassengerAccessTime,
)
from siri.models.extensions_1 import Extensions1
from siri.models.prediction_quality_structure import PredictionQualityStructure
from siri.models.recorded_departure_capacities import (
    RecordedDepartureCapacities,
)
from siri.models.recorded_departure_occupancy import RecordedDepartureOccupancy
from siri.models.stop_assignment_structure import StopAssignmentStructure
from siri.models.timing_point import TimingPoint
from siri.models.vehicle_at_stop import VehicleAtStop

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class OnwardCallStructure(AbstractMonitoredCallStructure):
    """
    Type Onwards CALLs at stop.

    :ivar vehicle_at_stop:
    :ivar timing_point:
    :ivar aimed_arrival_time:
    :ivar expected_arrival_time:
    :ivar latest_expected_arrival_time: Latest time at which a VEHICLE
        will arrive at stop. (since SIRI 2.1)
    :ivar expected_arrival_prediction_quality: Prediction quality,
        either as approximate level, or more quantitative percentile
        range of predictions that will fall within a given range of
        times. (since SIRI 2.0)
    :ivar arrival_prediction_unknown: If the producer is (temporarily)
        not able to deliver real-time predictions (e.g. because of a
        connection loss), he has various options (and combinations of
        them) to inform the consumer: (i) set Monitored to 'false' (ii)
        transmit ExpectedArrivalTime together with
        "PredictionInaccurate=true" (iii) drop/omit ExpectedArrivalTime
        (iv) set ArrivalStatus to 'noReport' However, this might
        introduce ambiguity: e.g. option (iii) might be interpreted as
        "on time" by one consumer, but also as "indefinite delay" by
        another consumer. To avoid this, the producer should transmit
        xxxPredictionUnknown instead of any expected times. (since SIRI
        2.1)
    :ivar arrival_status:
    :ivar arrival_cancellation_reason:
    :ivar arrival_proximity_text:
    :ivar arrival_platform_name:
    :ivar arrival_boarding_activity:
    :ivar arrival_stop_assignment: Assignment of planned, expected
        and/or recorded arrival at STOP POINT to a physical QUAY
        (platform). If not given, assume same as for departure. (since
        SIRI 2.0).
    :ivar arrival_formation_assignment:
    :ivar arrival_orientation_relative_to_quay:
    :ivar arrival_operator_refs:
    :ivar aimed_departure_time:
    :ivar expected_departure_time:
    :ivar provisional_expected_departure_time: Expected departure time
        of VEHICLE without waiting time due to operational actions. For
        people at stop this would normally be shown if different from
        Expected departure time. So if service decides not to wait may
        leave earlier than expected departure time (since SIRI 2.0).
    :ivar earliest_expected_departure_time: Earliest time at which
        VEHICLE may leave the stop. Used to secure connections. Used for
        passenger announcements. Passengers must be at boarding point by
        this time to be sure of catching VEHICLE. i.e. "Vehicle will not
        leave before this time" - may be revised from original aimed
        time. (since SIRI 2.0)
    :ivar expected_departure_prediction_quality: Prediction quality,
        either as approximate level, or more quantitative percentile
        range of predictions that will fall within a given range of
        times. (since SIRI 2.0)
    :ivar departure_prediction_unknown: If the producer is (temporarily)
        not able to deliver real-time predictions (e.g. because of a
        connection loss), he has various options (and combinations of
        them) to inform the consumer: (i) set Monitored to 'false' (ii)
        transmit ExpectedDepartureTime together with
        "PredictionInaccurate=true" (iii) drop/omit
        ExpectedDepartureTime (iv) set DepartureStatus to 'noReport'
        However, this might introduce ambiguity: e.g. option (iii) might
        be interpreted as "on time" by one consumer, but also as
        "indefinite delay" by another consumer. To avoid this, the
        producer should transmit xxxPredictionUnknown instead of any
        expected times. (since SIRI 2.1)
    :ivar aimed_latest_passenger_access_time:
    :ivar expected_latest_passenger_access_time:
    :ivar departure_status:
    :ivar departure_cancellation_reason:
    :ivar departure_proximity_text:
    :ivar departure_platform_name:
    :ivar departure_boarding_activity:
    :ivar departure_stop_assignment:
    :ivar departure_formation_assignment:
    :ivar departure_orientation_relative_to_quay:
    :ivar expected_departure_occupancy:
    :ivar expected_departure_capacities:
    :ivar recorded_departure_occupancy:
    :ivar recorded_departure_capacities:
    :ivar departure_operator_refs:
    :ivar aimed_headway_interval:
    :ivar expected_headway_interval:
    :ivar distance_from_stop: Distance of VEHICLE from stop of CALL as
        measured along ROUTE track. Only shown if detail level is
        'calls' or higher. Positive value denotes distance before stop.
        (since SIRI 2.0).
    :ivar number_of_stops_away: Count of stops along SERVICE PATTERN
        between current position of VEHICLE and stop of CALL as measured
        along ROUTE track. Only shown if detail level is 'calls' or
        higher. (since SIRI 2.0).
    :ivar extensions:
    """

    vehicle_at_stop: VehicleAtStop | None = field(
        default=None,
        metadata={
            "name": "VehicleAtStop",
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
    aimed_arrival_time: AimedArrivalTime | None = field(
        default=None,
        metadata={
            "name": "AimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_arrival_time: ExpectedArrivalTime | None = field(
        default=None,
        metadata={
            "name": "ExpectedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    latest_expected_arrival_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LatestExpectedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_arrival_prediction_quality: PredictionQualityStructure | None = (
        field(
            default=None,
            metadata={
                "name": "ExpectedArrivalPredictionQuality",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    arrival_prediction_unknown: EmptyType | None = field(
        default=None,
        metadata={
            "name": "ArrivalPredictionUnknown",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
    arrival_cancellation_reason: ArrivalCancellationReason | None = field(
        default=None,
        metadata={
            "name": "ArrivalCancellationReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_proximity_text: ArrivalProximityText | None = field(
        default=None,
        metadata={
            "name": "ArrivalProximityText",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_platform_name: ArrivalPlatformName | None = field(
        default=None,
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
    arrival_stop_assignment: list[StopAssignmentStructure] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalStopAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_formation_assignment: list[ArrivalFormationAssignment] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalFormationAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_orientation_relative_to_quay: list[
        ArrivalOrientationRelativeToQuay
    ] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalOrientationRelativeToQuay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_operator_refs: list[ArrivalOperatorRefs] = field(
        default_factory=list,
        metadata={
            "name": "ArrivalOperatorRefs",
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
    expected_departure_time: ExpectedDepartureTime | None = field(
        default=None,
        metadata={
            "name": "ExpectedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    provisional_expected_departure_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ProvisionalExpectedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    earliest_expected_departure_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "EarliestExpectedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_departure_prediction_quality: (
        PredictionQualityStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "ExpectedDeparturePredictionQuality",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_prediction_unknown: EmptyType | None = field(
        default=None,
        metadata={
            "name": "DeparturePredictionUnknown",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_latest_passenger_access_time: (
        AimedLatestPassengerAccessTime | None
    ) = field(
        default=None,
        metadata={
            "name": "AimedLatestPassengerAccessTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_latest_passenger_access_time: (
        ExpectedLatestPassengerAccessTime | None
    ) = field(
        default=None,
        metadata={
            "name": "ExpectedLatestPassengerAccessTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
    departure_cancellation_reason: DepartureCancellationReason | None = field(
        default=None,
        metadata={
            "name": "DepartureCancellationReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_proximity_text: DepartureProximityText | None = field(
        default=None,
        metadata={
            "name": "DepartureProximityText",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_platform_name: DeparturePlatformName | None = field(
        default=None,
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
    departure_stop_assignment: list[StopAssignmentStructure] = field(
        default_factory=list,
        metadata={
            "name": "DepartureStopAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_formation_assignment: list[DepartureFormationAssignment] = field(
        default_factory=list,
        metadata={
            "name": "DepartureFormationAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_orientation_relative_to_quay: list[
        DepartureOrientationRelativeToQuay
    ] = field(
        default_factory=list,
        metadata={
            "name": "DepartureOrientationRelativeToQuay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_departure_occupancy: list[ExpectedDepartureOccupancy] = field(
        default_factory=list,
        metadata={
            "name": "ExpectedDepartureOccupancy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_departure_capacities: list[ExpectedDepartureCapacities] = field(
        default_factory=list,
        metadata={
            "name": "ExpectedDepartureCapacities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    recorded_departure_occupancy: list[RecordedDepartureOccupancy] = field(
        default_factory=list,
        metadata={
            "name": "RecordedDepartureOccupancy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    recorded_departure_capacities: list[RecordedDepartureCapacities] = field(
        default_factory=list,
        metadata={
            "name": "RecordedDepartureCapacities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    departure_operator_refs: list[DepartureOperatorRefs] = field(
        default_factory=list,
        metadata={
            "name": "DepartureOperatorRefs",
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
    distance_from_stop: int | None = field(
        default=None,
        metadata={
            "name": "DistanceFromStop",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    number_of_stops_away: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfStopsAway",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
