from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_table_1 import (
    EnergyInfrastructureTable1,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureTablePublication1(PayloadPublication):
    class Meta:
        name = "EnergyInfrastructureTablePublication"

    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_infrastructure_table: list[EnergyInfrastructureTable1] = field(
        default_factory=list,
        metadata={
            "name": "energyInfrastructureTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "min_occurs": 1,
        },
    )
    energy_infrastructure_table_publication_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_energyInfrastructureTablePublicationExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            },
        )
    )
