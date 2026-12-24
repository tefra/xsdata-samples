from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.owner_type_enum_1 import OwnerTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class OwnerTypeEnum2:
    class Meta:
        name = "_OwnerTypeEnum"

    value: OwnerTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
