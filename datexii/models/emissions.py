from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.emission_classification_euro_enum_2 import (
    EmissionClassificationEuroEnum2,
)
from datexii.models.emissions_extension_type import EmissionsExtensionType
from datexii.models.low_emission_level_enum_2 import LowEmissionLevelEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Emissions:
    emission_classification_euro: EmissionClassificationEuroEnum2 | None = (
        field(
            default=None,
            metadata={
                "name": "emissionClassificationEuro",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/common",
            },
        )
    )
    emission_classification_other: list[str] = field(
        default_factory=list,
        metadata={
            "name": "emissionClassificationOther",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    emission_level: LowEmissionLevelEnum2 | None = field(
        default=None,
        metadata={
            "name": "emissionLevel",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    emissions_extension: EmissionsExtensionType | None = field(
        default=None,
        metadata={
            "name": "_emissionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
