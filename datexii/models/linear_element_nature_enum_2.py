from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.linear_element_nature_enum_1 import (
    LinearElementNatureEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LinearElementNatureEnum2:
    class Meta:
        name = "_LinearElementNatureEnum"

    value: LinearElementNatureEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
