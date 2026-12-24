from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_energy_source_ratio_2 import (
    ElectricEnergySourceRatio2,
)
from datexii.models.energy_product import EnergyProduct
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ElectricEnergy(EnergyProduct):
    carbon_dioxide_impact: float | None = field(
        default=None,
        metadata={
            "name": "carbonDioxideImpact",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    nuclear_waste_impact: float | None = field(
        default=None,
        metadata={
            "name": "nuclearWasteImpact",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    electric_energy_source_ratio: list[ElectricEnergySourceRatio2] = field(
        default_factory=list,
        metadata={
            "name": "electricEnergySourceRatio",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    electric_energy_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricEnergyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
