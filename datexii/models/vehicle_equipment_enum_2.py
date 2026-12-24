from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vehicle_equipment_enum_1 import VehicleEquipmentEnum1
from datexii.models.vehicle_equipment_enum_extension_type import (
    VehicleEquipmentEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class VehicleEquipmentEnum2:
    class Meta:
        name = "_VehicleEquipmentEnum"

    value: VehicleEquipmentEnum1 = field()
    extended_value: VehicleEquipmentEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
