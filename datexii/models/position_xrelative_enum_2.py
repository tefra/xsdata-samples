from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.position_xrelative_enum_1 import PositionXRelativeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class PositionXRelativeEnum2:
    class Meta:
        name = "_PositionXRelativeEnum"

    value: PositionXRelativeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
