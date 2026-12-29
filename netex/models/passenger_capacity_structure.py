from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .fare_class_enumeration import FareClassEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerCapacityStructure(DataManagedObjectStructure):
    """
    Type for a PASSENGER CAPACITY.

    Attributes:
        fare_class: Fare class for which capacity is specified. Default
            is any, i.e. capacity is for all FARE CLASSes.
        total_capacity: The total capacity of vehicles of the type. For
            a requirement this is the minimum needed.
        seating_capacity: The seating capacity of vehicles of the type.
            For a requirement this is the minimum needed.
        standing_capacity: The standing capacity of vehicles of the
            type. For a requirement this is the minimum needed.
        special_place_capacity: The number of special places on vehicles
            of the type, e.g. seats for the disabled. For a requirement
            this is the minimum needed.
        pushchair_capacity: The number of push chair places on vehicles
            of the type. For a requirement this is the minimum needed.
        wheelchair_place_capacity: The number of wheelchairs places on
            vehicles of the type. For a requirement this is the minimum
            needed.
        pram_place_capacity: The number of places on the vehicle that
            are suitable for prams. +v2.0
        bicycle_rack_capacity: The number of bicycle racks on the
            vehicle. Also non-rack places should be counted here. The
            name might change in future to BicycleCapacity. +v2.0
    """

    fare_class: FareClassEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "any",
        },
    )
    total_capacity: int | None = field(
        default=None,
        metadata={
            "name": "TotalCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    seating_capacity: int | None = field(
        default=None,
        metadata={
            "name": "SeatingCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    standing_capacity: int | None = field(
        default=None,
        metadata={
            "name": "StandingCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    special_place_capacity: int | None = field(
        default=None,
        metadata={
            "name": "SpecialPlaceCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pushchair_capacity: int | None = field(
        default=None,
        metadata={
            "name": "PushchairCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_place_capacity: int | None = field(
        default=None,
        metadata={
            "name": "WheelchairPlaceCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pram_place_capacity: int | None = field(
        default=None,
        metadata={
            "name": "PramPlaceCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bicycle_rack_capacity: int | None = field(
        default=None,
        metadata={
            "name": "BicycleRackCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
