from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_area import CtPivotArea

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotAreas:
    class Meta:
        name = "CT_PivotAreas"

    pivot_area: list[CtPivotArea] = field(
        default_factory=list,
        metadata={
            "name": "pivotArea",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
