from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.structure_type_enum_1 import StructureTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class StructureTypeEnum2:
    class Meta:
        name = "_StructureTypeEnum"

    value: StructureTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
