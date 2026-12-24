from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.emissions import Emissions
from datexii.models.fuel_type_enum_2 import FuelTypeEnum2
from datexii.models.gross_weight_characteristic import (
    GrossWeightCharacteristic,
)
from datexii.models.heaviest_axle_weight_characteristic import (
    HeaviestAxleWeightCharacteristic,
)
from datexii.models.height_characteristic import HeightCharacteristic
from datexii.models.length_characteristic import LengthCharacteristic
from datexii.models.load_type_enum_2 import LoadTypeEnum2
from datexii.models.number_of_axles_characteristic import (
    NumberOfAxlesCharacteristic,
)
from datexii.models.vehicle_characteristics_extension_type import (
    VehicleCharacteristicsExtensionType,
)
from datexii.models.vehicle_equipment_enum_2 import VehicleEquipmentEnum2
from datexii.models.vehicle_type_enum_2 import VehicleTypeEnum2
from datexii.models.vehicle_usage_enum_2 import VehicleUsageEnum2
from datexii.models.width_characteristic import WidthCharacteristic

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class VehicleCharacteristics:
    fuel_type: list[FuelTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "fuelType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    load_type: LoadTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "loadType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    vehicle_equipment: VehicleEquipmentEnum2 | None = field(
        default=None,
        metadata={
            "name": "vehicleEquipment",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    vehicle_type: list[VehicleTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "vehicleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    vehicle_usage: VehicleUsageEnum2 | None = field(
        default=None,
        metadata={
            "name": "vehicleUsage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    year_of_first_registration: int | None = field(
        default=None,
        metadata={
            "name": "yearOfFirstRegistration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    gross_weight_characteristic: list[GrossWeightCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "grossWeightCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 2,
        },
    )
    height_characteristic: list[HeightCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "heightCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 2,
        },
    )
    length_characteristic: list[LengthCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "lengthCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 2,
        },
    )
    width_characteristic: list[WidthCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "widthCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 2,
        },
    )
    heaviest_axle_weight_characteristic: list[
        HeaviestAxleWeightCharacteristic
    ] = field(
        default_factory=list,
        metadata={
            "name": "heaviestAxleWeightCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 2,
        },
    )
    number_of_axles_characteristic: list[NumberOfAxlesCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "numberOfAxlesCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 2,
        },
    )
    emissions: Emissions | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    vehicle_characteristics_extension: (
        VehicleCharacteristicsExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_vehicleCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
