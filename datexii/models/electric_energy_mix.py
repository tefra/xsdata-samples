from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_energy_source_ratio_1 import (
    ElectricEnergySourceRatio1,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_1 import Organisation1
from datexii.models.rates_1 import Rates1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ElectricEnergyMix:
    energy_product_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "energyProductName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    is_green_energy: bool | None = field(
        default=None,
        metadata={
            "name": "isGreenEnergy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    carbon_dioxide_impact: float | None = field(
        default=None,
        metadata={
            "name": "carbonDioxideImpact",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    nuclear_waste_impact: float | None = field(
        default=None,
        metadata={
            "name": "nuclearWasteImpact",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    not_available: bool | None = field(
        default=None,
        metadata={
            "name": "notAvailable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    electric_energy_source_ratio: list[ElectricEnergySourceRatio1] = field(
        default_factory=list,
        metadata={
            "name": "electricEnergySourceRatio",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_provider: Organisation1 | None = field(
        default=None,
        metadata={
            "name": "energyProvider",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    rates: Rates1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    electric_energy_mix_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricEnergyMixExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_mix_index: int = field(
        metadata={
            "name": "energyMixIndex",
            "type": "Attribute",
        }
    )
