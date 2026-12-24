from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_enum_1 import DirectionEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class DirectionEnum2:
    class Meta:
        name = "_DirectionEnum"

    value: DirectionEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
