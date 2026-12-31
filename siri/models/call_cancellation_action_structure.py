from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from siri.models.authority_ref_structure import AuthorityRefStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.line_ref import LineRef
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.part_of_journey_pattern_scope_calls_between_points import (
    PartOfJourneyPatternScopeCallsBetweenPoints,
)
from siri.models.part_of_journey_pattern_scope_selected_calls import (
    PartOfJourneyPatternScopeSelectedCalls,
)
from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef
from siri.models.validity_condition_structure import ValidityConditionStructure
from siri.models.vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CallCancellationActionStructure:
    """
    :ivar choice:
    :ivar choice_1:
    :ivar concerns_arrivals: Whether the cancellation concerns arrivals
        (default is “true”)
    :ivar concerns_departures: Whether the cancellation concerns
        departures (default is “true”)
    """

    choice: list[
        VehicleJourneyRef
        | DirectionRefStructure
        | LineRef
        | AuthorityRefStructure
        | ValidityConditionStructure
        | OperatorRefStructure
        | FramedVehicleJourneyRefStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DirectionOfLineRef",
                    "type": DirectionRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TransportAuthorityRef",
                    "type": AuthorityRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TimeScope",
                    "type": ValidityConditionStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": FramedVehicleJourneyRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 3,
        },
    )
    choice_1: (
        CallCancellationActionStructure.AllCallsBeforePointInJourneyPatterRef
        | CallCancellationActionStructure.AllCallsAfterPointInJourneyPatternRef
        | PartOfJourneyPatternScopeSelectedCalls
        | PartOfJourneyPatternScopeCallsBetweenPoints
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AllCallsBeforePointInJourneyPatterRef",
                    "type": ForwardRef(
                        "CallCancellationActionStructure.AllCallsBeforePointInJourneyPatterRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AllCallsAfterPointInJourneyPatternRef",
                    "type": ForwardRef(
                        "CallCancellationActionStructure.AllCallsAfterPointInJourneyPatternRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SelectedCalls",
                    "type": PartOfJourneyPatternScopeSelectedCalls,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "CallsBetweenPoints",
                    "type": PartOfJourneyPatternScopeCallsBetweenPoints,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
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
    class AllCallsBeforePointInJourneyPatterRef(PointInJourneyPatternRef):
        pass

    @dataclass(kw_only=True)
    class AllCallsAfterPointInJourneyPatternRef(PointInJourneyPatternRef):
        pass
