from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.fuel_type_enum_1 import FuelTypeEnum1
from datexii.models.fuel_type_enum_extension_type import (
    FuelTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class FuelTypeEnum2:
    class Meta:
        name = "_FuelTypeEnum"

    value: FuelTypeEnum1 = field()
    extended_value: FuelTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
