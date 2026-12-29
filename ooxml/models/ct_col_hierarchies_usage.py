from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_hierarchy_usage import CtHierarchyUsage

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtColHierarchiesUsage:
    class Meta:
        name = "CT_ColHierarchiesUsage"

    col_hierarchy_usage: list[CtHierarchyUsage] = field(
        default_factory=list,
        metadata={
            "name": "colHierarchyUsage",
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
