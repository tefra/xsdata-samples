from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_area_reference import CtPivotAreaReference

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotAreaReferences:
    class Meta:
        name = "CT_PivotAreaReferences"

    reference: list[CtPivotAreaReference] = field(
        default_factory=list,
        metadata={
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
