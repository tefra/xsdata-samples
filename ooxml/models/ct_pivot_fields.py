from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_field import CtPivotField

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotFields:
    class Meta:
        name = "CT_PivotFields"

    pivot_field: list[CtPivotField] = field(
        default_factory=list,
        metadata={
            "name": "pivotField",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
