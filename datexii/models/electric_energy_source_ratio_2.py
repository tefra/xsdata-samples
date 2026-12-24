from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_energy_source_type_enum_4 import (
    ElectricEnergySourceTypeEnum4,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.percentage_value import PercentageValue

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ElectricEnergySourceRatio2:
    class Meta:
        name = "ElectricEnergySourceRatio"

    energy_source: ElectricEnergySourceTypeEnum4 = field(
        metadata={
            "name": "energySource",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    other_energy_source: str | None = field(
        default=None,
        metadata={
            "name": "otherEnergySource",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "max_length": 1024,
        },
    )
    source_ratio_value: PercentageValue = field(
        metadata={
            "name": "sourceRatioValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    electric_energy_source_ratio_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricEnergySourceRatioExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
