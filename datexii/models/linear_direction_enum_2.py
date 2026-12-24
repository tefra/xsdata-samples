from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.linear_direction_enum_1 import LinearDirectionEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LinearDirectionEnum2:
    class Meta:
        name = "_LinearDirectionEnum"

    value: LinearDirectionEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
