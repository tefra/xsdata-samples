from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.position_yabsolute_enum_1 import PositionYAbsoluteEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class PositionYAbsoluteEnum2:
    class Meta:
        name = "_PositionYAbsoluteEnum"

    value: PositionYAbsoluteEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
