from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.capacity_management_measure_enum_1 import (
    CapacityManagementMeasureEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class CapacityManagementMeasureEnum2:
    class Meta:
        name = "_CapacityManagementMeasureEnum"

    value: CapacityManagementMeasureEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
