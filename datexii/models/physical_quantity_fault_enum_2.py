from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.physical_quantity_fault_enum_1 import (
    PhysicalQuantityFaultEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class PhysicalQuantityFaultEnum2:
    class Meta:
        name = "_PhysicalQuantityFaultEnum"

    value: PhysicalQuantityFaultEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
