from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.fuel_type_enum import FuelTypeEnum
from siri.models.gross_weight_characteristic import GrossWeightCharacteristic
from siri.models.heaviest_axle_weight_characteristic import (
    HeaviestAxleWeightCharacteristic,
)
from siri.models.height_characteristic import HeightCharacteristic
from siri.models.length_characteristic import LengthCharacteristic
from siri.models.load_type_enum import LoadTypeEnum
from siri.models.number_of_axles_characteristic import (
    NumberOfAxlesCharacteristic,
)
from siri.models.vehicle_equipment_enum import VehicleEquipmentEnum
from siri.models.vehicle_type_enum import VehicleTypeEnum
from siri.models.vehicle_usage_enum import VehicleUsageEnum
from siri.models.width_characteristic import WidthCharacteristic

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class VehicleCharacteristics:
    fuel_type: FuelTypeEnum | None = field(
        default=None,
        metadata={
            "name": "fuelType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    load_type: LoadTypeEnum | None = field(
        default=None,
        metadata={
            "name": "loadType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    vehicle_equipment: VehicleEquipmentEnum | None = field(
        default=None,
        metadata={
            "name": "vehicleEquipment",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    vehicle_type: list[VehicleTypeEnum] = field(
        default_factory=list,
        metadata={
            "name": "vehicleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    vehicle_usage: VehicleUsageEnum | None = field(
        default=None,
        metadata={
            "name": "vehicleUsage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    gross_weight_characteristic: list[GrossWeightCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "grossWeightCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_occurs": 2,
        },
    )
    height_characteristic: list[HeightCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "heightCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_occurs": 2,
        },
    )
    length_characteristic: list[LengthCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "lengthCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_occurs": 2,
        },
    )
    width_characteristic: list[WidthCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "widthCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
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
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_occurs": 2,
        },
    )
    number_of_axles_characteristic: list[NumberOfAxlesCharacteristic] = field(
        default_factory=list,
        metadata={
            "name": "numberOfAxlesCharacteristic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_occurs": 2,
        },
    )
    vehicle_characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "vehicleCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
