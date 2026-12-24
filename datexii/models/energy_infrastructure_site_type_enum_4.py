from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_site_type_enum_2 import (
    EnergyInfrastructureSiteTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureSiteTypeEnum4:
    class Meta:
        name = "_EnergyInfrastructureSiteTypeEnum"

    value: EnergyInfrastructureSiteTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
