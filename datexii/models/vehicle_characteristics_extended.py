from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.age_characteristic import AgeCharacteristic
from datexii.models.engine_power_characteristics import (
    EnginePowerCharacteristics,
)
from datexii.models.engine_type_enum_2 import EngineTypeEnum2
from datexii.models.hazardous_materials import HazardousMaterials
from datexii.models.number_plate_characteristics import (
    NumberPlateCharacteristics,
)
from datexii.models.numerical_emission_values import NumericalEmissionValues
from datexii.models.owner_characteristic import OwnerCharacteristic
from datexii.models.regulated_characteristics import RegulatedCharacteristics
from datexii.models.speed import Speed
from datexii.models.trailer_characteristics import TrailerCharacteristics
from datexii.models.vehicle_registration_characteristics import (
    VehicleRegistrationCharacteristics,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class VehicleCharacteristicsExtended:
    engine_type: EngineTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "engineType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    age_characteristic: list[AgeCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "ageCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
            "max_occurs": 2,
        },
    )
    maximum_design_speed: Speed | None = field(
        default=None,
        metadata={
            "name": "maximumDesignSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    trailer_characteristics: TrailerCharacteristics | None = field(
        default=None,
        metadata={
            "name": "trailerCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    hazardous_materials: HazardousMaterials | None = field(
        default=None,
        metadata={
            "name": "hazardousMaterials",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    owner_characteristic: OwnerCharacteristic | None = field(
        default=None,
        metadata={
            "name": "ownerCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    number_plate_characteristics: NumberPlateCharacteristics | None = field(
        default=None,
        metadata={
            "name": "numberPlateCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    engine_power_characteristics: list[EnginePowerCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "enginePowerCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
            "max_occurs": 2,
        },
    )
    numerical_emission_values: list[NumericalEmissionValues] = field(
        default_factory=list,
        metadata={
            "name": "numericalEmissionValues",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
            "max_occurs": 2,
        },
    )
    vehicle_registration_characteristics: (
        VehicleRegistrationCharacteristics | None
    ) = field(
        default=None,
        metadata={
            "name": "vehicleRegistrationCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    regulated_characteristics: list[RegulatedCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "regulatedCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
