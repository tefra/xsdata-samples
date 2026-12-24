from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.equipment_or_system_type_enum_1 import (
    EquipmentOrSystemTypeEnum1,
)
from datexii.models.equipment_or_system_type_enum_extension_type import (
    EquipmentOrSystemTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class EquipmentOrSystemTypeEnum2:
    class Meta:
        name = "_EquipmentOrSystemTypeEnum"

    value: EquipmentOrSystemTypeEnum1 = field()
    extended_value: EquipmentOrSystemTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
