from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.unit_of_speed_enum_1 import UnitOfSpeedEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class UnitOfSpeedEnum2:
    class Meta:
        name = "_UnitOfSpeedEnum"

    value: UnitOfSpeedEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
