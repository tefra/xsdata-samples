from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_adj_point2_d import CtAdjPoint2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPath2DlineTo:
    class Meta:
        name = "CT_Path2DLineTo"

    pt: CtAdjPoint2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
