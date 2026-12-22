from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.authority_ref_structure import AuthorityRefStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.line_ref import LineRef
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef
from siri.models.validity_condition_structure import ValidityConditionStructure
from siri.models.vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CallCancellationActionStructure:
    """
    :ivar vehicle_journey_ref:
    :ivar direction_of_line_ref: Reference to the direction of the
        VEHICLE JOURNEY
    :ivar line_ref:
    :ivar transport_authority_ref: AUTHORITY to which the VEHICLE
        JOURNEY belongs
    :ivar time_scope: Time scope of the DATED VEHICLE JOURNEY
    :ivar operator_ref: Reference to the OPERATOR of the DATED VEHICLE
        JOURNEY to cancel
    :ivar dated_vehicle_journey_ref: Identification of the DATED VEHICLE
        JOURNEY to cancel
    :ivar all_calls_before_point_in_journey_patter_ref: All Calls before
        this point (not include)
    :ivar all_calls_after_point_in_journey_pattern_ref: All Calls after
        this point (not include)
    :ivar selected_calls: List of (non consecutive) Calls
    :ivar calls_between_points: All Calls between, but not including,
        the from and to points.
    :ivar concerns_arrivals: Whether the cancellation concerns arrivals
        (default is “true”)
    :ivar concerns_departures: Whether the cancellation concerns
        departures (default is “true”)
    """

    vehicle_journey_ref: VehicleJourneyRef | None = field(
        default=None,
        metadata={
            "name": "VehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction_of_line_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionOfLineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRef | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    transport_authority_ref: AuthorityRefStructure | None = field(
        default=None,
        metadata={
            "name": "TransportAuthorityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    time_scope: ValidityConditionStructure | None = field(
        default=None,
        metadata={
            "name": "TimeScope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    dated_vehicle_journey_ref: FramedVehicleJourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    all_calls_before_point_in_journey_patter_ref: (
        PointInJourneyPatternRef | None
    ) = field(
        default=None,
        metadata={
            "name": "AllCallsBeforePointInJourneyPatterRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    all_calls_after_point_in_journey_pattern_ref: (
        PointInJourneyPatternRef | None
    ) = field(
        default=None,
        metadata={
            "name": "AllCallsAfterPointInJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    selected_calls: CallCancellationActionStructure.SelectedCalls | None = (
        field(
            default=None,
            metadata={
                "name": "SelectedCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    calls_between_points: (
        CallCancellationActionStructure.CallsBetweenPoints | None
    ) = field(
        default=None,
        metadata={
            "name": "CallsBetweenPoints",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    concerns_arrivals: bool | None = field(
        default=None,
        metadata={
            "name": "ConcernsArrivals",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    concerns_departures: bool | None = field(
        default=None,
        metadata={
            "name": "ConcernsDepartures",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )

    @dataclass(kw_only=True)
    class SelectedCalls:
        """
        :ivar point_in_journey_pattern_ref: If attribute VisitCount is
            omitted then there will be no filtering based on VisitCount.
            I.e. if this stop is visited several times in the same
            vehicle journey then all those calls are affected.
        """

        point_in_journey_pattern_ref: list[PointInJourneyPatternRef] = field(
            default_factory=list,
            metadata={
                "name": "PointInJourneyPatternRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class CallsBetweenPoints:
        """
        :ivar from_point_in_journey_pattern_ref: The first call at this
            point is assumed.
        :ivar to_point_in_journey_pattern_ref: The last call at this
            point is assumed.
        """

        from_point_in_journey_pattern_ref: PointInJourneyPatternRef = field(
            metadata={
                "name": "FromPointInJourneyPatternRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        to_point_in_journey_pattern_ref: PointInJourneyPatternRef = field(
            metadata={
                "name": "ToPointInJourneyPatternRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
