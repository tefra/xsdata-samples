from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_hierarchy import CtPivotHierarchy

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotHierarchies:
    class Meta:
        name = "CT_PivotHierarchies"

    pivot_hierarchy: list[CtPivotHierarchy] = field(
        default_factory=list,
        metadata={
            "name": "pivotHierarchy",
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
