from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vehicle_type_enum_1 import VehicleTypeEnum1
from datexii.models.vehicle_type_enum_extension_type import (
    VehicleTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class VehicleTypeEnum2:
    class Meta:
        name = "_VehicleTypeEnum"

    value: VehicleTypeEnum1 = field()
    extended_value: VehicleTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
