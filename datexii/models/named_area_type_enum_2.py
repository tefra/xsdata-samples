from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.named_area_type_enum_1 import NamedAreaTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class NamedAreaTypeEnum2:
    class Meta:
        name = "_NamedAreaTypeEnum"

    value: NamedAreaTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
