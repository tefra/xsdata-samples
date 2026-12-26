from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from siri.models.compound_train_ref import CompoundTrainRef
from siri.models.entrance_to_vehicle_ref import EntranceToVehicleRef
from siri.models.fare_class_enumeration import FareClassEnumeration
from siri.models.group_reservation_structure import GroupReservationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.occupancy_enumeration import OccupancyEnumeration
from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_element_ref import TrainElementRef
from siri.models.train_in_compound_train_ref import TrainInCompoundTrainRef
from siri.models.train_ref import TrainRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleOccupancyStructure:
    """
    Real-time occupancies of a VEHICLE (by fare class).

    Could be feedback from an automatic passenger counting system (APC) or
    estimated values from statistics. (since SIRI 2.1).

    :ivar compound_train_ref:
    :ivar train_ref_or_train_in_compound_train_ref:
    :ivar train_element_ref_or_train_component_ref:
    :ivar entrance_to_vehicle_ref:
    :ivar fare_class: Fare class in VEHICLE for which occupancy or
        capacities are specified.
    :ivar passenger_category: Adult, child, wheelchair etc.
    :ivar occupancy_level: An approximate figure of how occupied or full
        a VEHICLE and its parts are, e.g. 'manySeatsAvailable' or
        'standingRoomOnly'. More accurate data can be provided by the
        individual occupancies or capacities below.
    :ivar occupancy_percentage: Utilised percentage of maximum payload
        after departing the STOP POINT.
    :ivar alighting_count: Total number of alighting passengers for this
        vehicle journey at this STOP POINT.
    :ivar boarding_count: Total number of boarding passengers for this
        vehicle journey at this STOP POINT.
    :ivar onboard_count: Total number of passengers on-board after
        departing the STOP POINT.
    :ivar special_places_occupied: Total number of special places, e.g.
        seats for the disabled or lounge seats, that are occupied after
        departing the STOP POINT.
    :ivar pushchairs_onboard_count: Total number of pushchairs on-board
        after departing the STOP POINT.
    :ivar wheelchairs_onboard_count: Total number of wheelchairs on-
        board after departing the STOP POINT.
    :ivar prams_onboard_count: Total number of prams on-board after
        departing the STOP POINT.
    :ivar bicycle_onboard_count: Total number of bicycles on-board,
        i.e., number of bicycle racks that are occupied after departing
        the STOP POINT.
    :ivar total_number_of_reserved_seats: Total number of booked seats
        from individual and group reservations.
    :ivar group_reservation: Reservations of travel groups, i.e., name
        of group and number of seats booked.
    """

    compound_train_ref: CompoundTrainRef | None = field(
        default=None,
        metadata={
            "name": "CompoundTrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_ref_or_train_in_compound_train_ref: (
        TrainRef | TrainInCompoundTrainRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainInCompoundTrainRef",
                    "type": TrainInCompoundTrainRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    train_element_ref_or_train_component_ref: (
        TrainElementRef | TrainComponentRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainElementRef",
                    "type": TrainElementRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainComponentRef",
                    "type": TrainComponentRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    entrance_to_vehicle_ref: EntranceToVehicleRef | None = field(
        default=None,
        metadata={
            "name": "EntranceToVehicleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    fare_class: FareClassEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    passenger_category: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "PassengerCategory",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    occupancy_level: OccupancyEnumeration | None = field(
        default=None,
        metadata={
            "name": "OccupancyLevel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    occupancy_percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "OccupancyPercentage",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": Decimal(0),
        },
    )
    alighting_count: int | None = field(
        default=None,
        metadata={
            "name": "AlightingCount",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    boarding_count: int | None = field(
        default=None,
        metadata={
            "name": "BoardingCount",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "OnboardCount",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    special_places_occupied: int | None = field(
        default=None,
        metadata={
            "name": "SpecialPlacesOccupied",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    pushchairs_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "PushchairsOnboardCount",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    wheelchairs_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "WheelchairsOnboardCount",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    prams_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "PramsOnboardCount",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    bicycle_onboard_count: int | None = field(
        default=None,
        metadata={
            "name": "BicycleOnboardCount",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    total_number_of_reserved_seats: int | None = field(
        default=None,
        metadata={
            "name": "TotalNumberOfReservedSeats",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    group_reservation: list[GroupReservationStructure] = field(
        default_factory=list,
        metadata={
            "name": "GroupReservation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
