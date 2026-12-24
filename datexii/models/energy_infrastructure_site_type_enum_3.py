from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_site_type_enum_1 import (
    EnergyInfrastructureSiteTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureSiteTypeEnum3:
    class Meta:
        name = "_EnergyInfrastructureSiteTypeEnum"

    value: EnergyInfrastructureSiteTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
