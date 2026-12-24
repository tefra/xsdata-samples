from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.micrograms_concentration_value import (
    MicrogramsConcentrationValue,
)
from datexii.models.pollutant_type_enum_2 import PollutantTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Pollution:
    pollutant_type: PollutantTypeEnum2 = field(
        metadata={
            "name": "pollutantType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    pollutant_concentration: MicrogramsConcentrationValue | None = field(
        default=None,
        metadata={
            "name": "pollutantConcentration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    pollution_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pollutionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
