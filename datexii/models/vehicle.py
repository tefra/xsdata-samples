from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.axle_spacing import AxleSpacing
from datexii.models.axle_weight import AxleWeight
from datexii.models.extension_type import ExtensionType
from datexii.models.hazardous_materials import HazardousMaterials
from datexii.models.multilingual_string import MultilingualString
from datexii.models.vehicle_characteristics import VehicleCharacteristics
from datexii.models.vehicle_status_enum_2 import VehicleStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Vehicle:
    anonymized_vehicle_reference: str | None = field(
        default=None,
        metadata={
            "name": "anonymizedVehicleReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    vehicle_colour: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "vehicleColour",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    vehicle_country_of_origin: str | None = field(
        default=None,
        metadata={
            "name": "vehicleCountryOfOrigin",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 2,
        },
    )
    vehicle_identifier: str | None = field(
        default=None,
        metadata={
            "name": "vehicleIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    vehicle_manufacturer: str | None = field(
        default=None,
        metadata={
            "name": "vehicleManufacturer",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    vehicle_model: str | None = field(
        default=None,
        metadata={
            "name": "vehicleModel",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    vehicle_registration_plate_identifier: str | None = field(
        default=None,
        metadata={
            "name": "vehicleRegistrationPlateIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    vehicle_status: VehicleStatusEnum2 | None = field(
        default=None,
        metadata={
            "name": "vehicleStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    vehicle_characteristics: VehicleCharacteristics | None = field(
        default=None,
        metadata={
            "name": "vehicleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    axle_spacing_on_vehicle: list[AxleSpacing] = field(
        default_factory=list,
        metadata={
            "name": "axleSpacingOnVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    specific_axle_weight: list[AxleWeight] = field(
        default_factory=list,
        metadata={
            "name": "specificAxleWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    hazardous_goods_associated_with_vehicle: HazardousMaterials | None = field(
        default=None,
        metadata={
            "name": "hazardousGoodsAssociatedWithVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    vehicle_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
