from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_application_non_visual_drawing_props import (
    CtApplicationNonVisualDrawingProps,
)
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import (
    CtNonVisualGroupDrawingShapeProps,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtGroupShapeNonVisual3:
    class Meta:
        name = "CT_GroupShapeNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    c_nv_grp_sp_pr: CtNonVisualGroupDrawingShapeProps = field(
        metadata={
            "name": "cNvGrpSpPr",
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
