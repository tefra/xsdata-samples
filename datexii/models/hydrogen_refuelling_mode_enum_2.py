from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.hydrogen_refuelling_mode_enum_1 import (
    HydrogenRefuellingModeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class HydrogenRefuellingModeEnum2:
    class Meta:
        name = "_HydrogenRefuellingModeEnum"

    value: HydrogenRefuellingModeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
