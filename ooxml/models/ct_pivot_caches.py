from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_cache import CtPivotCache

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotCaches:
    class Meta:
        name = "CT_PivotCaches"

    pivot_cache: list[CtPivotCache] = field(
        default_factory=list,
        metadata={
            "name": "pivotCache",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
