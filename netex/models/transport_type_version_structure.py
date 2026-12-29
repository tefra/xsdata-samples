from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal
from typing import ForwardRef

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .deck_plan_ref import DeckPlanRef
from .entity_in_version_structure import DataManagedObjectStructure
from .fuel_type_enumeration import FuelTypeEnumeration
from .multilingual_string import MultilingualString
from .passenger_capacity_structure import PassengerCapacityStructure
from .private_code import PrivateCode
from .propulsion_type_enumeration import PropulsionTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportTypeVersionStructure(DataManagedObjectStructure):
    """
    Type for a TRANSPORT TYPE.

    Attributes:
        name: Name of TRANSPORT TYPE.
        short_name: Short Name of TRANSPORT TYPE.
        description: Description of TRANSPORT TYPE.
        private_code: DEPRECATED - use privateCodes. -v2.0
        euro_class: Euroclass of the vehicle type.
        reversing_direction: Whether vehicles of the type have a
            reversing direction.
        self_propelled: Whether vehicles of the type are self-propelled.
        propulsion_types: List of types of power used +v2.0
        propulsion_type: Type of power used. DEPRECATED -v2.0
        fuel_types: The list of types of fuel used by a vehicle of the
            type. +v2.0
        fuel_type_or_type_of_fuel:
        maximum_range: Maximum range between refuelling. +v1.2.2
        maximum_velocity: Maximum velocity in m/s. +v2.0.0
        transport_mode: PT MODE associated with VEHICLE TYPE. +v1.2.2
        passenger_capacity: Total Number of passengers that VEHICLE TYPE
            can carry.
        deck_plan_ref:
    """

    class Meta:
        name = "TransportType_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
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
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    euro_class: str | None = field(
        default=None,
        metadata={
            "name": "EuroClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    reversing_direction: bool | None = field(
        default=None,
        metadata={
            "name": "ReversingDirection",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    self_propelled: bool | None = field(
        default=None,
        metadata={
            "name": "SelfPropelled",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    propulsion_types: Sequence[PropulsionTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PropulsionTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    propulsion_type: PropulsionTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PropulsionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fuel_types: Sequence[FuelTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "FuelTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    fuel_type_or_type_of_fuel: (
        TransportTypeVersionStructure.FuelType
        | TransportTypeVersionStructure.TypeOfFuel
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FuelType",
                    "type": ForwardRef(
                        "TransportTypeVersionStructure.FuelType"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TypeOfFuel",
                    "type": ForwardRef(
                        "TransportTypeVersionStructure.TypeOfFuel"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    maximum_range: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumRange",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_velocity: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumVelocity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "TransportMode",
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
    deck_plan_ref: DeckPlanRef | None = field(
        default=None,
        metadata={
            "name": "DeckPlanRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class FuelType:
        value: FuelTypeEnumeration = field()

    @dataclass(kw_only=True)
    class TypeOfFuel:
        value: FuelTypeEnumeration = field()
