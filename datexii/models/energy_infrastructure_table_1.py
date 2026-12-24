from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_site_1 import (
    EnergyInfrastructureSite1,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureTable1:
    class Meta:
        name = "EnergyInfrastructureTable"

    table_name: str | None = field(
        default=None,
        metadata={
            "name": "tableName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "max_length": 1024,
        },
    )
    energy_infrastructure_site: list[EnergyInfrastructureSite1] = field(
        default_factory=list,
        metadata={
            "name": "energyInfrastructureSite",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "min_occurs": 1,
        },
    )
    energy_infrastructure_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
