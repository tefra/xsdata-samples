from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_source_enum_1 import EnergySourceEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class EnergySourceEnum3:
    class Meta:
        name = "_EnergySourceEnum"

    value: EnergySourceEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
