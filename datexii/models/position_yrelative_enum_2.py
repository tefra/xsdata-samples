from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.position_yrelative_enum_1 import PositionYRelativeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class PositionYRelativeEnum2:
    class Meta:
        name = "_PositionYRelativeEnum"

    value: PositionYRelativeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
