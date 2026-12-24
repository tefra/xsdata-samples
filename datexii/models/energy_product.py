from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_rate import EnergyRate
from datexii.models.energy_rate_reference import EnergyRateReference
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_2 import Organisation2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyProduct:
    energy_product_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "energyProductName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    is_green_energy: bool | None = field(
        default=None,
        metadata={
            "name": "isGreenEnergy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_rate_by_reference: list[EnergyRateReference] = field(
        default_factory=list,
        metadata={
            "name": "energyRateByReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_product_information: str | None = field(
        default=None,
        metadata={
            "name": "energyProductInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    renewable_energy_evidence: str | None = field(
        default=None,
        metadata={
            "name": "renewableEnergyEvidence",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    mobility_service_provider: list[Organisation2] = field(
        default_factory=list,
        metadata={
            "name": "mobilityServiceProvider",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_rate: list[EnergyRate] = field(
        default_factory=list,
        metadata={
            "name": "energyRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_product_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyProductExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
