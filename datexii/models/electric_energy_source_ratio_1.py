from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_energy_source_type_enum_3 import (
    ElectricEnergySourceTypeEnum3,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.percentage_value import PercentageValue

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ElectricEnergySourceRatio1:
    class Meta:
        name = "ElectricEnergySourceRatio"

    energy_source: ElectricEnergySourceTypeEnum3 = field(
        metadata={
            "name": "energySource",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        }
    )
    other_energy_source: str | None = field(
        default=None,
        metadata={
            "name": "otherEnergySource",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "max_length": 1024,
        },
    )
    source_ratio_value: PercentageValue = field(
        metadata={
            "name": "sourceRatioValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        }
    )
    electric_energy_source_ratio_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricEnergySourceRatioExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
