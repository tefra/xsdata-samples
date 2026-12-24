from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.layout_enum_1 import LayoutEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class LayoutEnum2:
    class Meta:
        name = "_LayoutEnum"

    value: LayoutEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
