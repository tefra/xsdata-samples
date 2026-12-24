from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.environmental_obstruction_type_enum_2 import (
    EnvironmentalObstructionTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.obstruction import Obstruction

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class EnvironmentalObstruction(Obstruction):
    depth: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    environmental_obstruction_type: EnvironmentalObstructionTypeEnum2 = field(
        metadata={
            "name": "environmentalObstructionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    environmental_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_environmentalObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
