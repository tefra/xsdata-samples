from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.environmental_obstruction_type_enum import (
    EnvironmentalObstructionTypeEnum,
)
from siri.models.extension_type import ExtensionType
from siri.models.obstruction import Obstruction

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class EnvironmentalObstruction(Obstruction):
    depth: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    environmental_obstruction_type: EnvironmentalObstructionTypeEnum = field(
        metadata={
            "name": "environmentalObstructionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    environmental_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "environmentalObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
