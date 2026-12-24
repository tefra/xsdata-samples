from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_energy_source_type_enum_2 import (
    ElectricEnergySourceTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ElectricEnergySourceTypeEnum4:
    class Meta:
        name = "_ElectricEnergySourceTypeEnum"

    value: ElectricEnergySourceTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
