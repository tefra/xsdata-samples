from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_energy_source_type_enum_1 import (
    ElectricEnergySourceTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ElectricEnergySourceTypeEnum3:
    class Meta:
        name = "_ElectricEnergySourceTypeEnum"

    value: ElectricEnergySourceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
