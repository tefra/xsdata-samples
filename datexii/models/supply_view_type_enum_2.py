from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.supply_view_type_enum_1 import SupplyViewTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SupplyViewTypeEnum2:
    class Meta:
        name = "_SupplyViewTypeEnum"

    value: SupplyViewTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
