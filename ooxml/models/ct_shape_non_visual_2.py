from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import (
    CtNonVisualDrawingShapeProps,
)

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtShapeNonVisual2:
    class Meta:
        name = "CT_ShapeNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    c_nv_sp_pr: CtNonVisualDrawingShapeProps = field(
        metadata={
            "name": "cNvSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
