from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.equipment_type_enum_1 import EquipmentTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class EquipmentTypeEnum3:
    class Meta:
        name = "_EquipmentTypeEnum"

    value: EquipmentTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
