from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.infrastructure_damage_type_enum_2 import (
    InfrastructureDamageTypeEnum2,
)
from datexii.models.obstruction import Obstruction

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class InfrastructureDamageObstruction(Obstruction):
    infrastructure_damage_type: InfrastructureDamageTypeEnum2 = field(
        metadata={
            "name": "infrastructureDamageType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    infrastructure_damage_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_infrastructureDamageObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
