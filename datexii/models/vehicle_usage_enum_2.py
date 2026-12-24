from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vehicle_usage_enum_1 import VehicleUsageEnum1
from datexii.models.vehicle_usage_enum_extension_type import (
    VehicleUsageEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class VehicleUsageEnum2:
    class Meta:
        name = "_VehicleUsageEnum"

    value: VehicleUsageEnum1 = field()
    extended_value: VehicleUsageEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
