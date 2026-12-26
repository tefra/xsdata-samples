from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDateTime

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
from siri.models.extra_call import ExtraCall
from siri.models.facility_change_element import FacilityChangeElement
from siri.models.facility_condition_element import FacilityConditionElement
from siri.models.formation_condition import FormationCondition
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.occupancy import Occupancy
from siri.models.order import Order
from siri.models.prediction_inaccurate import PredictionInaccurate
from siri.models.prediction_inaccurate_reason import PredictionInaccurateReason
from siri.models.prediction_quality_structure import PredictionQualityStructure
from siri.models.recorded_departure_capacities import (
    RecordedDepartureCapacities,
)
from siri.models.recorded_departure_occupancy import RecordedDepartureOccupancy
from siri.models.situation_ref import SituationRef
from siri.models.stop_assignment_structure import StopAssignmentStructure
from siri.models.stop_point_name import StopPointName
from siri.models.stop_point_ref import StopPointRef
from siri.models.timing_point import TimingPoint
from siri.models.visit_number import VisitNumber

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedCallStructure:
    """
    Type for real-time info about a VEHICLE JOURNEY Stop.

    :ivar stop_point_ref:
    :ivar visit_number:
    :ivar order:
    :ivar stop_point_name: Name of SCHEDULED STOP POINT. (Unbounded
        since SIRI 2.0)
    :ivar extra_call_or_cancellation:
    :ivar prediction_inaccurate:
    :ivar prediction_inaccurate_reason:
    :ivar occupancy:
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
    :ivar choice:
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
    :ivar choice_1:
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
    :ivar choice_2:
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

    stop_point_ref: StopPointRef = field(
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    visit_number: VisitNumber | None = field(
        default=None,
        metadata={
            "name": "VisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    order: Order | None = field(
        default=None,
        metadata={
            "name": "Order",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_name: list[StopPointName] = field(
        default_factory=list,
        metadata={
            "name": "StopPointName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extra_call_or_cancellation: ExtraCall | bool | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExtraCall",
                    "type": ExtraCall,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Cancellation",
                    "type": bool,
                    "namespace": "http://www.siri.org.uk/siri",
                    "empty_value": "false",
                },
            ),
        },
    )
    prediction_inaccurate: PredictionInaccurate | None = field(
        default=None,
        metadata={
            "name": "PredictionInaccurate",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    prediction_inaccurate_reason: PredictionInaccurateReason | None = field(
        default=None,
        metadata={
            "name": "PredictionInaccurateReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    occupancy: Occupancy | None = field(
        default=None,
        metadata={
            "name": "Occupancy",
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
    choice: list[
        ExpectedArrivalTime
        | XmlDateTime
        | PredictionQualityStructure
        | EmptyType
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExpectedArrivalTime",
                    "type": ExpectedArrivalTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "LatestExpectedArrivalTime",
                    "type": XmlDateTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedArrivalPredictionQuality",
                    "type": PredictionQualityStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ArrivalPredictionUnknown",
                    "type": EmptyType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "max_occurs": 3,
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
    choice_1: list[
        ExpectedDepartureTime
        | EstimatedCallStructure.ProvisionalExpectedDepartureTime
        | EstimatedCallStructure.EarliestExpectedDepartureTime
        | PredictionQualityStructure
        | EmptyType
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExpectedDepartureTime",
                    "type": ExpectedDepartureTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ProvisionalExpectedDepartureTime",
                    "type": ForwardRef(
                        "EstimatedCallStructure.ProvisionalExpectedDepartureTime"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "EarliestExpectedDepartureTime",
                    "type": ForwardRef(
                        "EstimatedCallStructure.EarliestExpectedDepartureTime"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedDeparturePredictionQuality",
                    "type": PredictionQualityStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DeparturePredictionUnknown",
                    "type": EmptyType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "max_occurs": 4,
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
    choice_2: list[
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

    @dataclass(kw_only=True)
    class ProvisionalExpectedDepartureTime:
        value: XmlDateTime = field()

    @dataclass(kw_only=True)
    class EarliestExpectedDepartureTime:
        value: XmlDateTime = field()
