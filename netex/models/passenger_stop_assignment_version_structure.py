from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .boarding_position import BoardingPosition
from .boarding_position_ref import BoardingPositionRef
from .passenger_boarding_position_assignments_rel_structure import (
    PassengerBoardingPositionAssignmentsRelStructure,
)
from .quay import Quay
from .quay_ref import QuayRef
from .stop_assignment_version_structure import StopAssignmentVersionStructure
from .stop_place import StopPlace
from .stop_place_ref import StopPlaceRef
from .taxi_rank_ref import TaxiRankRef
from .taxi_stand_ref import TaxiStandRef
from .train_stop_assignments_rel_structure import (
    TrainStopAssignmentsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerStopAssignmentVersionStructure(StopAssignmentVersionStructure):
    """
    Type for a PASSENGER STOP ASSIGNMENT.
    """

    class Meta:
        name = "PassengerStopAssignment_VersionStructure"

    taxi_rank_ref_or_stop_place_ref_or_stop_place: (
        TaxiRankRef | StopPlaceRef | StopPlace | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TaxiRankRef",
                    "type": TaxiRankRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "StopPlaceRef",
                    "type": StopPlaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "StopPlace",
                    "type": StopPlace,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    taxi_stand_ref_or_quay_ref_or_quay: (
        TaxiStandRef | QuayRef | Quay | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TaxiStandRef",
                    "type": TaxiStandRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "QuayRef",
                    "type": QuayRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Quay",
                    "type": Quay,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    boarding_position_ref_or_boarding_position: (
        BoardingPositionRef | BoardingPosition | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BoardingPositionRef",
                    "type": BoardingPositionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BoardingPosition",
                    "type": BoardingPosition,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    passenger_boarding_position_assignments_or_train_elements: Sequence[
        PassengerBoardingPositionAssignmentsRelStructure
        | TrainStopAssignmentsRelStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "passengerBoardingPositionAssignments",
                    "type": PassengerBoardingPositionAssignmentsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "trainElements",
                    "type": TrainStopAssignmentsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
