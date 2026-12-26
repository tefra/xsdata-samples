from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from siri.models.facility_ref import FacilityRef
from siri.models.facility_structure import FacilityStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.passenger_capacity_structure import PassengerCapacityStructure
from siri.models.train_component import TrainComponent
from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_size_enumeration import TrainSizeEnumeration
from siri.models.type_of_fuel_enumeration import TypeOfFuelEnumeration
from siri.models.vehicle_feature import VehicleFeature

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainStructure:
    """
    Type for TRAIN. (since SIRI 2.1).

    :ivar train_code: Identifier for TRAIN.
    :ivar name: Name of VEHICLE TYPE.
    :ivar short_name: Short Name of VEHICLE TYPE.
    :ivar description: Description of VEHICLE TYPE.
    :ivar private_code:
    :ivar reversing_direction: Whether vehicles of the type have a
        reversing direction.
    :ivar self_propelled: Whether vehicles of the type are self-
        propelled.
    :ivar type_of_fuel: The type of fuel used by a vehicle of the type.
    :ivar euro_class: Euroclass of the vehicle type. Corresponds to the
        12-digit European Identification Number (EIN).
    :ivar maximum_passenger_capacities: Break down of capacities by FARE
        CLASS, i.e., maximum number of passengers that TRAIN ELEMENT can
        carry.
    :ivar low_floor: Whether Vehicle is low floor to facilitate access
        by the mobility impaired.
    :ivar has_lift_or_ramp: Whether vehicle has lift or ramp to
        facilitate wheelchair access.
    :ivar has_hoist: Whether vehicle has hoist for wheelchair access.
    :ivar length: The length of a VEHICLE of the type.
    :ivar width: The width of a VEHICLE of the type.
    :ivar height: The length of a VEHICLE of the type.
    :ivar weight: The weight of a VEHICLE of the type.
    :ivar facilities: Facilities of VEHICLE TYPE.
    :ivar number_of_cars: Number of cars needed in TRAIN.
    :ivar train_size_type: Nature of TRAIN size, e.g "short", "long",
        "normal". Default is "normal".
    :ivar train_components: Ordered collection of TRAIN COMPONENTs
        making up the TRAIN.
    """

    train_code: str | None = field(
        default=None,
        metadata={
            "name": "TrainCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    short_name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    description: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    private_code: str | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    reversing_direction: bool | None = field(
        default=None,
        metadata={
            "name": "ReversingDirection",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    self_propelled: bool | None = field(
        default=None,
        metadata={
            "name": "SelfPropelled",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    type_of_fuel: TypeOfFuelEnumeration | None = field(
        default=None,
        metadata={
            "name": "TypeOfFuel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    euro_class: str | None = field(
        default=None,
        metadata={
            "name": "EuroClass",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_passenger_capacities: (
        TrainStructure.MaximumPassengerCapacities | None
    ) = field(
        default=None,
        metadata={
            "name": "MaximumPassengerCapacities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    low_floor: bool | None = field(
        default=None,
        metadata={
            "name": "LowFloor",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    has_lift_or_ramp: bool | None = field(
        default=None,
        metadata={
            "name": "HasLiftOrRamp",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    has_hoist: bool | None = field(
        default=None,
        metadata={
            "name": "HasHoist",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    width: Decimal | None = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    height: Decimal | None = field(
        default=None,
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    weight: Decimal | None = field(
        default=None,
        metadata={
            "name": "Weight",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facilities: TrainStructure.Facilities | None = field(
        default=None,
        metadata={
            "name": "Facilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    number_of_cars: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfCars",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_size_type: TrainSizeEnumeration | None = field(
        default=None,
        metadata={
            "name": "TrainSizeType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "normal",
        },
    )
    train_components: TrainStructure.TrainComponents | None = field(
        default=None,
        metadata={
            "name": "TrainComponents",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class MaximumPassengerCapacities:
        maximum_passenger_capacity: list[PassengerCapacityStructure] = field(
            default_factory=list,
            metadata={
                "name": "MaximumPassengerCapacity",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Facilities:
        vehicle_feature_or_facility_or_facility_ref: list[
            VehicleFeature | FacilityStructure | FacilityRef
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "VehicleFeature",
                        "type": VehicleFeature,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "Facility",
                        "type": FacilityStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "FacilityRef",
                        "type": FacilityRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class TrainComponents:
        train_component_ref_or_train_component: list[
            TrainComponentRef | TrainComponent
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "TrainComponentRef",
                        "type": TrainComponentRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "TrainComponent",
                        "type": TrainComponent,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )
