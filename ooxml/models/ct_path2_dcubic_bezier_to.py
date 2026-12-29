from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_adj_point2_d import CtAdjPoint2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPath2DcubicBezierTo:
    class Meta:
        name = "CT_Path2DCubicBezierTo"

    pt: list[CtAdjPoint2D] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
            "min_occurs": 3,
            "max_occurs": 3,
        },
    )
