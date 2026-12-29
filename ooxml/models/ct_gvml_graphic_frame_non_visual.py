from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_graphic_frame_properties import (
    CtNonVisualGraphicFrameProperties,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGvmlGraphicFrameNonVisual:
    class Meta:
        name = "CT_GvmlGraphicFrameNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    c_nv_graphic_frame_pr: CtNonVisualGraphicFrameProperties = field(
        metadata={
            "name": "cNvGraphicFramePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
