from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .train_component_stop_assignment_version_structure import (
    TrainComponentStopAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentStopAssignment(
    TrainComponentStopAssignmentVersionStructure
):
    """
    The association of a DECK ENTRANCE of a VEHICLE's DECK PLAN with a
    TRAIN and TRAIN COMPONENT and a specific STOP PLACE, QUAY and possibly
    BOARDING POSITION.

    NOTE: may indicate which side of VEHICLE door is. +v2.0.

    Attributes:
        train_ref:
        vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref:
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
        boarding_use: Whether alignment is for boarding use. Default is
            'true'.
        alighting_use: Whether alignment is for alighting use. Default
            is 'true'.
        private_code: DEPRECATED - use privateCodes. -v2.0
        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point:
        arrives_forwards: Whether VEHICLE or TRAIN arrives at stop
            travelling in a forwards direction, i.e. operational
            orientation. Default is true. +v2.0
        departs_forwards: Whether VEHICLE or TRAIN departs from stop
            travelling in a forwards direction, i.e. operational
            orientation. Default is true.. Default is true. +v2.0
        arrives_from_left: Whether VEHICLE or TRAIN is expected to
            arrive at the QUAY from the left of a bystander facing the
            track edge of the platform. Default is true. +v2.0
        departs_to_right: Whether VEHICLE or TRAIN is expected to depart
            from the QUAY to the right of a bystander facing the track
            edge of the platform. Default is true. +v2.0
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    train_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    train_component_ref_or_train_component_view: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    position_of_train_element: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    boarding_position_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    is_allowed: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    entrance_to_vehicle: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    deck_entrance_assignments: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    boarding_use: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alighting_use: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    private_code: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    arrives_forwards: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    departs_forwards: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    arrives_from_left: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    departs_to_right: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
