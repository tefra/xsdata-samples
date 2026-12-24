from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_compass_enum_1 import DirectionCompassEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class DirectionCompassEnum2:
    class Meta:
        name = "_DirectionCompassEnum"

    value: DirectionCompassEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
