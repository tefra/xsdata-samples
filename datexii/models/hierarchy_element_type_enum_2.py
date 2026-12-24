from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.hierarchy_element_type_enum_1 import (
    HierarchyElementTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class HierarchyElementTypeEnum2:
    class Meta:
        name = "_HierarchyElementTypeEnum"

    value: HierarchyElementTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
