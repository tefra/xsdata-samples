from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.steep_hill_direction_type_enum_1 import (
    SteepHillDirectionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class SteepHillDirectionTypeEnum2:
    class Meta:
        name = "_SteepHillDirectionTypeEnum"

    value: SteepHillDirectionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
