from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_monitored_call_structure import (
    AbstractMonitoredCallStructure,
)
from siri.models.actual_arrival_time import ActualArrivalTime
from siri.models.actual_departure_time import ActualDepartureTime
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
from siri.models.control_action_ref_structure import ControlActionRefStructure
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
from siri.models.facility_change_element import FacilityChangeElement
from siri.models.facility_condition_element import FacilityConditionElement
from siri.models.formation_condition import FormationCondition
from siri.models.location_structure import LocationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.prediction_quality_structure import PredictionQualityStructure
from siri.models.recorded_departure_capacities import (
    RecordedDepartureCapacities,
)
from siri.models.recorded_departure_occupancy import RecordedDepartureOccupancy
from siri.models.situation_ref import SituationRef
from siri.models.stop_assignment_structure import StopAssignmentStructure
from siri.models.timing_point import TimingPoint
from siri.models.vehicle_at_stop import VehicleAtStop

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoredCallStructure(AbstractMonitoredCallStructure):
    """
    Type for Current CALL at stop.

    :ivar vehicle_at_stop:
    :ivar vehicle_location_at_stop: Exact location that VEHICLE will
        take up / or has taken at STOP POINT.
    :ivar reverses_at_stop: Whether VEHICLE will reverse at stop.
        Default is 'false'.
    :ivar platform_traversal: For Rail, whether this is a platform
        traversal at speed, typically triggering an announcement to
        stand back from platform. If so Boarding Activity of arrival and
        deparure should be passthrough.
    :ivar signal_status: Status of signal clearance for TRAIN. This may
        affect the prioritiisition and emphasis given to arrival or
        departure on displays - e.g. cleared trains appear first,
        flashing in green.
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
    :ivar call_note: Text annotation that applies to this CALL.
    :ivar formation_condition: Information about a change of the
        formation (e.g. TRAIN composition) or changes of vehicles within
        the formation. (since SIRI 2.1)
    :ivar facility_condition_element: Information about a change of
        Equipment availability at stop or on vehicle that may affect
        access or use.
    :ivar facility_change_element:
    :ivar situation_ref:
    :ivar control_action_ref: Reference to a ControlAction having
        possible consequences on the EstimatedVehicleJourney. Note that
        if the ControlAction is the master ControlAction of a
        GroupOfControlActions it is assumed that the reference is valid
        for all the ControlActions of the group.
    :ivar aimed_arrival_time:
    :ivar actual_arrival_time_or_expected_arrival_time:
    :ivar latest_expected_arrival_time: Latest time at which a VEHICLE
        will arrive at stop. (since SIRI 2.0)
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
    :ivar actual_departure_time_or_expected_departure_time:
    :ivar provisional_expected_departure_time: Expected departure time
        of VEHICLE without waiting time due to operational actions. For
        people at stop this would normally be shown if different from
        Expected Departure time. (since SIRI 2.0).
    :ivar earliest_expected_departure_time: Earliest time at which
        VEHICLE may leave the stop. Used to secure connections.
        Passengers must be at boarding point by this time to be sure of
        catching VEHICLE. (since SIRI 2.0)
    :ivar expected_departure_prediction_quality: Prediction quality,
        either as approcimate level, or more quantitatyive percentile
        range of predictions will fall within a given range of times.
        (since SIRI 2.0)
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
    :ivar choice:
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
    vehicle_location_at_stop: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "VehicleLocationAtStop",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    reverses_at_stop: bool | None = field(
        default=None,
        metadata={
            "name": "ReversesAtStop",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    platform_traversal: bool | None = field(
        default=None,
        metadata={
            "name": "PlatformTraversal",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    signal_status: str | None = field(
        default=None,
        metadata={
            "name": "SignalStatus",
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
    call_note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "CallNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    formation_condition: list[FormationCondition] = field(
        default_factory=list,
        metadata={
            "name": "FormationCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_condition_element: list[FacilityConditionElement] = field(
        default_factory=list,
        metadata={
            "name": "FacilityConditionElement",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_change_element: FacilityChangeElement | None = field(
        default=None,
        metadata={
            "name": "FacilityChangeElement",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: list[SituationRef] = field(
        default_factory=list,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_ref: ControlActionRefStructure | None = field(
        default=None,
        metadata={
            "name": "ControlActionRef",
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
    latest_expected_arrival_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LatestExpectedArrivalTime",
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
    choice: list[
        ExpectedDepartureOccupancy
        | ExpectedDepartureCapacities
        | RecordedDepartureOccupancy
        | RecordedDepartureCapacities
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExpectedDepartureOccupancy",
                    "type": ExpectedDepartureOccupancy,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedDepartureCapacities",
                    "type": ExpectedDepartureCapacities,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "RecordedDepartureOccupancy",
                    "type": RecordedDepartureOccupancy,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "RecordedDepartureCapacities",
                    "type": RecordedDepartureCapacities,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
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
