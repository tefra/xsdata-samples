from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_non_visual_content_part_properties import (
    CtNonVisualContentPartProperties,
)
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWordprocessingContentPartNonVisual:
    class Meta:
        name = "CT_WordprocessingContentPartNonVisual"

    c_nv_pr: CtNonVisualDrawingProps | None = field(
        default=None,
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    c_nv_content_part_pr: CtNonVisualContentPartProperties | None = field(
        default=None,
        metadata={
            "name": "cNvContentPartPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
