from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .deck_plan_ref import DeckPlanRef
from .entity_in_version_structure import DataManagedObjectStructure
from .equipments_rel_structure import EquipmentsRelStructure
from .fare_classes import FareClasses
from .multilingual_string import MultilingualString
from .passenger_capacities_rel_structure import PassengerCapacitiesRelStructure
from .passenger_capacity_structure import PassengerCapacityStructure
from .service_facility_sets_rel_structure import (
    ServiceFacilitySetsRelStructure,
)
from .train_element_type_type_enumeration import (
    TrainElementTypeTypeEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainElementTypeVersionStructure(DataManagedObjectStructure):
    """
    Type for a TRAIN ELEMENT TYPE.

    Attributes:
        name: Name of TRAIN ELEMENT TYPE.
        description: Description of TRAIN ELEMENT TYPE.
        train_element_type: Type of TRAIN ELEMENT TYPE. NB There is a
            name class with the supertype. Fix in v2.0
        fare_classes:
        passenger_capacity: Total Number of passengers that TRAIN
            ELEMENT TYPE. can carry.
        capacities: Break down of Capacities by FARE CLASS.
        low_floor: Whether Vehicle is low floor to facilitate access by
            the mobility impaired.
        has_lift_or_ramp: Whether vehicle has lift or ramp to facilitate
            wheelchair access.
        has_hoist: Whether vehicle has hoist for wheelchair access.
        hoist_operating_radius: Distance from VEHICLE needed to operate
            hoist.
        boarding_height: Maximum step height to board. +v1.1
        gap_to_platform: Expected maximal gap between VEHICLE and
            platform. +v1.1
        length: The length of a VEHICLE of the type.
        width: The width of a VEHICLE of the type. +v1.1
        height: The height of a VEHICLE of the type. +v1.1
        weight: The weight of a VEHICLE of the type. +v1.1
        first_axle_height: The height of the first axle of a VEHICLE of
            the type.
        monitored: Whether real-time data is normally available for the
            VEHICLE TYPE (this can be the vehicle position, but also the
            speed, charging level, passenger counting, etc.).
        facilities: Facilities in TRAIN ELEMENT TYPE.
        equipments: Actual EQUIPMENT on element.
        deck_plan_ref:
    """

    class Meta:
        name = "TrainElementType_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    train_element_type: TrainElementTypeTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "TrainElementType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_classes: FareClasses | None = field(
        default=None,
        metadata={
            "name": "FareClasses",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passenger_capacity: PassengerCapacityStructure | None = field(
        default=None,
        metadata={
            "name": "PassengerCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    capacities: PassengerCapacitiesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    low_floor: bool | None = field(
        default=None,
        metadata={
            "name": "LowFloor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_lift_or_ramp: bool | None = field(
        default=None,
        metadata={
            "name": "HasLiftOrRamp",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_hoist: bool | None = field(
        default=None,
        metadata={
            "name": "HasHoist",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    hoist_operating_radius: Decimal | None = field(
        default=None,
        metadata={
            "name": "HoistOperatingRadius",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "BoardingHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gap_to_platform: Decimal | None = field(
        default=None,
        metadata={
            "name": "GapToPlatform",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    width: Decimal | None = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height: Decimal | None = field(
        default=None,
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    weight: Decimal | None = field(
        default=None,
        metadata={
            "name": "Weight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    first_axle_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "FirstAxleHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    facilities: ServiceFacilitySetsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    equipments: EquipmentsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_plan_ref: DeckPlanRef | None = field(
        default=None,
        metadata={
            "name": "DeckPlanRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
