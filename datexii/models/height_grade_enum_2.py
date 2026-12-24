from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.height_grade_enum_1 import HeightGradeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class HeightGradeEnum2:
    class Meta:
        name = "_HeightGradeEnum"

    value: HeightGradeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
