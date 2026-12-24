from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_site_status_2 import (
    EnergyInfrastructureSiteStatus2,
)
from datexii.models.energy_infrastructure_table_versioned_reference_2 import (
    EnergyInfrastructureTableVersionedReference2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureStatusPublication2(PayloadPublication):
    class Meta:
        name = "EnergyInfrastructureStatusPublication"

    table_reference: list[EnergyInfrastructureTableVersionedReference2] = (
        field(
            default_factory=list,
            metadata={
                "name": "tableReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            },
        )
    )
    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_infrastructure_site_status: list[
        EnergyInfrastructureSiteStatus2
    ] = field(
        default_factory=list,
        metadata={
            "name": "energyInfrastructureSiteStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_infrastructure_status_publication_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureStatusPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
