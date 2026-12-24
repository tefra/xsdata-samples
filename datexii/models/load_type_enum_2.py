from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.load_type_enum_1 import LoadTypeEnum1
from datexii.models.load_type_enum_extension_type import (
    LoadTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class LoadTypeEnum2:
    class Meta:
        name = "_LoadTypeEnum"

    value: LoadTypeEnum1 = field()
    extended_value: LoadTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
