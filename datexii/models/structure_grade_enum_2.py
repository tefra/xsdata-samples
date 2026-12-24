from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.structure_grade_enum_1 import StructureGradeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class StructureGradeEnum2:
    class Meta:
        name = "_StructureGradeEnum"

    value: StructureGradeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
