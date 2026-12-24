from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.vehicle_characteristics import VehicleCharacteristics
from datexii.models.vehicle_status_enum_2 import VehicleStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class GroupOfVehiclesInvolved:
    number_of_vehicles: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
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
    group_of_vehicles_involved_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_groupOfVehiclesInvolvedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
