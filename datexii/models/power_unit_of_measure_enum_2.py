from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.power_unit_of_measure_enum_1 import PowerUnitOfMeasureEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class PowerUnitOfMeasureEnum2:
    class Meta:
        name = "_PowerUnitOfMeasureEnum"

    value: PowerUnitOfMeasureEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
