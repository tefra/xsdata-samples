from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.obstruction_type_enum_1 import ObstructionTypeEnum1
from datexii.models.obstruction_type_enum_extension_type import (
    ObstructionTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ObstructionTypeEnum2:
    class Meta:
        name = "_ObstructionTypeEnum"

    value: ObstructionTypeEnum1 = field()
    extended_value: ObstructionTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
