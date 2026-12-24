from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.calculation_type_enum_1 import CalculationTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class CalculationTypeEnum2:
    class Meta:
        name = "_CalculationTypeEnum"

    value: CalculationTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
