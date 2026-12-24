from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.winter_equipment_management_type_enum_1 import (
    WinterEquipmentManagementTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class WinterEquipmentManagementTypeEnum2:
    class Meta:
        name = "_WinterEquipmentManagementTypeEnum"

    value: WinterEquipmentManagementTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
