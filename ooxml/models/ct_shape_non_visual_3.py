from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_application_non_visual_drawing_props import (
    CtApplicationNonVisualDrawingProps,
)
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import (
    CtNonVisualDrawingShapeProps,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtShapeNonVisual3:
    class Meta:
        name = "CT_ShapeNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    c_nv_sp_pr: CtNonVisualDrawingShapeProps = field(
        metadata={
            "name": "cNvSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    nv_pr: CtApplicationNonVisualDrawingProps = field(
        metadata={
            "name": "nvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
