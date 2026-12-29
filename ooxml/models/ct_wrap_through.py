from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_wrap_path import CtWrapPath
from ooxml.models.st_wrap_text import StWrapText

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWrapThrough:
    class Meta:
        name = "CT_WrapThrough"

    wrap_polygon: CtWrapPath = field(
        metadata={
            "name": "wrapPolygon",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    wrap_text: StWrapText = field(
        metadata={
            "name": "wrapText",
            "type": "Attribute",
        }
    )
    dist_l: int | None = field(
        default=None,
        metadata={
            "name": "distL",
            "type": "Attribute",
        },
    )
    dist_r: int | None = field(
        default=None,
        metadata={
            "name": "distR",
            "type": "Attribute",
        },
    )
