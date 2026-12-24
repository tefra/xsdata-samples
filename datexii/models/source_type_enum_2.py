from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.source_type_enum_1 import SourceTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class SourceTypeEnum2:
    class Meta:
        name = "_SourceTypeEnum"

    value: SourceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
