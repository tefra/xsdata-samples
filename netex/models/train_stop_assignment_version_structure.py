from __future__ import annotations

from dataclasses import dataclass, field

from .boarding_position_ref_structure import BoardingPositionRefStructure
from .deck_entrance_assignments_rel_structure import (
    DeckEntranceAssignmentsRelStructure,
)
from .dynamic_stop_assignment_ref import DynamicStopAssignmentRef
from .multilingual_string import MultilingualString
from .passenger_stop_assignment_ref import PassengerStopAssignmentRef
from .powered_train_ref import PoweredTrainRef
from .stop_assignment_version_structure import StopAssignmentVersionStructure
from .train_component_ref import TrainComponentRef
from .train_component_view import TrainComponentView
from .train_ref import TrainRef
from .unpowered_train_ref import UnpoweredTrainRef
from .vehicle_journey_stop_assignment_ref import (
    VehicleJourneyStopAssignmentRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainStopAssignmentVersionStructure(StopAssignmentVersionStructure):
    """
    DEPRECATED - Use PASSENGER BOARDING POSITION ASSIGNMENT.

    Attributes:
        vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref:
        train_ref:
        train_component_ref_or_train_component_view:
        position_of_train_element: Relative position of TRAIN ELEMENT.
        boarding_position_ref: BOARDING POSITION to which TRAIN
            COMPONENT at SCHEDULED STOP POINT is to be assigned.
        is_allowed: Whether assignment permits or forbids any use of
            TRAIN COMPONENT at specified stop. Default is true. +V2.0
        entrance_to_vehicle: Text description of A specific ENTRANCE to
            the VEHICLE. E.g. Front, rear. NB DECK ENTRANCE ASSIGNMENT
            can be used to make structured reference.
        deck_entrance_assignments: DECK ENTRANCE assigned. +v2.0
    """

    class Meta:
        name = "TrainStopAssignment_VersionStructure"

    vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref: (
        DynamicStopAssignmentRef
        | VehicleJourneyStopAssignmentRef
        | PassengerStopAssignmentRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DynamicStopAssignmentRef",
                    "type": DynamicStopAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleJourneyStopAssignmentRef",
                    "type": VehicleJourneyStopAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerStopAssignmentRef",
                    "type": PassengerStopAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    train_ref: UnpoweredTrainRef | PoweredTrainRef | TrainRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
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
            ),
        },
    )
    train_component_ref_or_train_component_view: (
        TrainComponentRef | TrainComponentView | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainComponentRef",
                    "type": TrainComponentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainComponentView",
                    "type": TrainComponentView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    position_of_train_element: int | None = field(
        default=None,
        metadata={
            "name": "PositionOfTrainElement",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_position_ref: BoardingPositionRefStructure | None = field(
        default=None,
        metadata={
            "name": "BoardingPositionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "IsAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    entrance_to_vehicle: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "EntranceToVehicle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_entrance_assignments: DeckEntranceAssignmentsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "deckEntranceAssignments",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
