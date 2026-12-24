from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.cause_type_enum_1 import CauseTypeEnum1
from datexii.models.cause_type_enum_extension_type import (
    CauseTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class CauseTypeEnum2:
    class Meta:
        name = "_CauseTypeEnum"

    value: CauseTypeEnum1 = field()
    extended_value: CauseTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
