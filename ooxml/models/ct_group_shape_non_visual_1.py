from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import (
    CtNonVisualGroupDrawingShapeProps,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"


@dataclass(kw_only=True)
class CtGroupShapeNonVisual1:
    class Meta:
        name = "CT_GroupShapeNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    c_nv_grp_sp_pr: CtNonVisualGroupDrawingShapeProps = field(
        metadata={
            "name": "cNvGrpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
