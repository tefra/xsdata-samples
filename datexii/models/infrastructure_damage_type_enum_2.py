from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.infrastructure_damage_type_enum_1 import (
    InfrastructureDamageTypeEnum1,
)
from datexii.models.infrastructure_damage_type_enum_extension_type import (
    InfrastructureDamageTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class InfrastructureDamageTypeEnum2:
    class Meta:
        name = "_InfrastructureDamageTypeEnum"

    value: InfrastructureDamageTypeEnum1 = field()
    extended_value: InfrastructureDamageTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
