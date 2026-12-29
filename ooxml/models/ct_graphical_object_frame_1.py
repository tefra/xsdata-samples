from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_graphical_object_frame_non_visual_1 import (
    CtGraphicalObjectFrameNonVisual1,
)
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtGraphicalObjectFrame1:
    class Meta:
        name = "CT_GraphicalObjectFrame"

    nv_graphic_frame_pr: CtGraphicalObjectFrameNonVisual1 = field(
        metadata={
            "name": "nvGraphicFramePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    xfrm: CtTransform2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    graphic: Graphic = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    macro: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    f_published: bool = field(
        default=False,
        metadata={
            "name": "fPublished",
            "type": "Attribute",
        },
    )
