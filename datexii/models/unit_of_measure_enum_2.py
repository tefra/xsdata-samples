from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.unit_of_measure_enum_1 import UnitOfMeasureEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class UnitOfMeasureEnum2:
    class Meta:
        name = "_UnitOfMeasureEnum"

    value: UnitOfMeasureEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
