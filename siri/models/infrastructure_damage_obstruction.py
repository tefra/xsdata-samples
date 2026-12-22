from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.infrastructure_damage_type_enum import (
    InfrastructureDamageTypeEnum,
)
from siri.models.obstruction import Obstruction

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class InfrastructureDamageObstruction(Obstruction):
    infrastructure_damage_type: InfrastructureDamageTypeEnum = field(
        metadata={
            "name": "infrastructureDamageType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    infrastructure_damage_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "infrastructureDamageObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
