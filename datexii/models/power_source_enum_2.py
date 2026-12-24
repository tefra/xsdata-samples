from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.power_source_enum_1 import PowerSourceEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class PowerSourceEnum2:
    class Meta:
        name = "_PowerSourceEnum"

    value: PowerSourceEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
