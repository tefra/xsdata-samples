from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.house_number_side_enum_1 import HouseNumberSideEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


@dataclass(kw_only=True)
class HouseNumberSideEnum2:
    class Meta:
        name = "_HouseNumberSideEnum"

    value: HouseNumberSideEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
