from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.height_type_enum_1 import HeightTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class HeightTypeEnum2:
    class Meta:
        name = "_HeightTypeEnum"

    value: HeightTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
