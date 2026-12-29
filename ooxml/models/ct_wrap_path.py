from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_point2_d import CtPoint2D

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWrapPath:
    class Meta:
        name = "CT_WrapPath"

    start: CtPoint2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    line_to: list[CtPoint2D] = field(
        default_factory=list,
        metadata={
            "name": "lineTo",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
            "min_occurs": 2,
        },
    )
    edited: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
