from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.weight_type_enum_1 import WeightTypeEnum1
from datexii.models.weight_type_enum_extension_type import (
    WeightTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class WeightTypeEnum2:
    class Meta:
        name = "_WeightTypeEnum"

    value: WeightTypeEnum1 = field()
    extended_value: WeightTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
