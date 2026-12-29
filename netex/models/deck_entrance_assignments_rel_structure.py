from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .boarding_position_ref_structure import BoardingPositionRefStructure
from .containment_aggregation_structure import ContainmentAggregationStructure
from .deck_vehicle_entrance_ref import DeckVehicleEntranceRef
from .dynamic_stop_assignment_ref import DynamicStopAssignmentRef
from .entrance_setting_enumeration import EntranceSettingEnumeration
from .locatable_spot_range_ref_structure import LocatableSpotRangeRefStructure
from .multilingual_string import MultilingualString
from .other_deck_entrance_ref import OtherDeckEntranceRef
from .passenger_entrance_ref import PassengerEntranceRef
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
class DeckEntranceAssignmentsRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of DECK ENTRANCE ASSIGNMENTs.
    """

    class Meta:
        name = "deckEntranceAssignments_RelStructure"

    deck_entrance_assignment: Sequence[DeckEntranceAssignment] = field(
        default_factory=list,
        metadata={
            "name": "DeckEntranceAssignment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class PassengerBoardingPositionAssignmentVersionStructure(
    StopAssignmentVersionStructure
):
    """
    Type for a PASSENGER BOARDING POSITION ASSIGNMENT.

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
        name = "PassengerBoardingPositionAssignment_VersionStructure"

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


@dataclass(kw_only=True)
class DeckEntranceAssignmentVersionStructure(
    PassengerBoardingPositionAssignmentVersionStructure
):
    """
    Type for a DECK ENTRANCE ASSIGNMENT.

    Attributes:
        deck_entrance_ref:
        entrance_setting: Default setting for doors when while at stop -
            are the doors held open, shut or locked shut.
        start_spot: Start of range of LOCATABLE SPOTs.
        end_spot: End of range of LOCATABLE SPOTs.
    """

    class Meta:
        name = "DeckEntranceAssignment_VersionStructure"

    deck_entrance_ref: (
        OtherDeckEntranceRef | DeckVehicleEntranceRef | PassengerEntranceRef
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OtherDeckEntranceRef",
                    "type": OtherDeckEntranceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeckVehicleEntranceRef",
                    "type": DeckVehicleEntranceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerEntranceRef",
                    "type": PassengerEntranceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    entrance_setting: EntranceSettingEnumeration | None = field(
        default=None,
        metadata={
            "name": "EntranceSetting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_spot: LocatableSpotRangeRefStructure | None = field(
        default=None,
        metadata={
            "name": "StartSpot",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_spot: Sequence[LocatableSpotRangeRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "EndSpot",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class DeckEntranceAssignment(DeckEntranceAssignmentVersionStructure):
    """
    The association of a DECK ENTRANCE of a VEHICLE's DECK PLAN with a
    TRAIN and TRAIN COMPONENT and a specific STOP PLACE, QUAY and possibly
    BOARDING POSITION.

    NOTE: may indicate which side of VEHICLE door is. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
