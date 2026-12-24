from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_source_enum_2 import EnergySourceEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class EnergySourceEnum4:
    class Meta:
        name = "_EnergySourceEnum"

    value: EnergySourceEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
