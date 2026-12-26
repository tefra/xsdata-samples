from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.compound_train_ref import CompoundTrainRef
from siri.models.entrance_to_vehicle_ref import EntranceToVehicleRef
from siri.models.fare_class_enumeration import FareClassEnumeration
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_element_ref import TrainElementRef
from siri.models.train_in_compound_train_ref import TrainInCompoundTrainRef
from siri.models.train_ref import TrainRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PassengerCapacityStructure:
    """
    Real-time capacities of a VEHICLE (by fare class), i.e., number of
    available seats.

    Alternative way to communicate occupancy measurements. (since SIRI
    2.1).

    :ivar compound_train_ref:
    :ivar train_ref_or_train_in_compound_train_ref:
    :ivar train_element_ref_or_train_component_ref:
    :ivar entrance_to_vehicle_ref:
    :ivar fare_class: Fare class in VEHICLE for which occupancy or
        capacities are specified.
    :ivar passenger_category: Adult, child, wheelchair etc.
    :ivar total_capacity: The total capacity of the vehicle in number of
        passengers.
    :ivar seating_capacity: The seating capacity of the vehicle in
        number of passengers.
    :ivar standing_capacity: The standing capacity of the vehicle in
        number of passengers.
    :ivar special_place_capacity: The number of special places on the
        vehicle, e.g. seats for the disabled or lounge seats.
    :ivar pushchair_capacity: The number of push chair places on the
        vehicle.
    :ivar wheelchair_place_capacity: The number of wheelchair places on
        the vehicle.
    :ivar pram_place_capacity: The number of places on the vehicle that
        are suitable for prams.
    :ivar bicycle_rack_capacity: The number of bicycle racks on the
        vehicle.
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
    total_capacity: int | None = field(
        default=None,
        metadata={
            "name": "TotalCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    seating_capacity: int | None = field(
        default=None,
        metadata={
            "name": "SeatingCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    standing_capacity: int | None = field(
        default=None,
        metadata={
            "name": "StandingCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    special_place_capacity: int | None = field(
        default=None,
        metadata={
            "name": "SpecialPlaceCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    pushchair_capacity: int | None = field(
        default=None,
        metadata={
            "name": "PushchairCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    wheelchair_place_capacity: int | None = field(
        default=None,
        metadata={
            "name": "WheelchairPlaceCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    pram_place_capacity: int | None = field(
        default=None,
        metadata={
            "name": "PramPlaceCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    bicycle_rack_capacity: int | None = field(
        default=None,
        metadata={
            "name": "BicycleRackCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
