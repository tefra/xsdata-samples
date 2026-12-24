from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access_equipment_enum_1 import AccessEquipmentEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AccessEquipmentEnum2:
    class Meta:
        name = "_AccessEquipmentEnum"

    value: AccessEquipmentEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
