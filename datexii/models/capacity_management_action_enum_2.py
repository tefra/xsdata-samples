from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.capacity_management_action_enum_1 import (
    CapacityManagementActionEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class CapacityManagementActionEnum2:
    class Meta:
        name = "_CapacityManagementActionEnum"

    value: CapacityManagementActionEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
