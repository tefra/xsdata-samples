from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_fmt import CtPivotFmt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPivotFmts:
    class Meta:
        name = "CT_PivotFmts"

    pivot_fmt: list[CtPivotFmt] = field(
        default_factory=list,
        metadata={
            "name": "pivotFmt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
