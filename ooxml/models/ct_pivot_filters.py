from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_filter import CtPivotFilter

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotFilters:
    class Meta:
        name = "CT_PivotFilters"

    filter: list[CtPivotFilter] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
