from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.equipment_or_system_fault_type_enum_1 import (
    EquipmentOrSystemFaultTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class EquipmentOrSystemFaultTypeEnum2:
    class Meta:
        name = "_EquipmentOrSystemFaultTypeEnum"

    value: EquipmentOrSystemFaultTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
