from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_graphic_frame_non_visual import CtGraphicFrameNonVisual
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"


@dataclass(kw_only=True)
class CtGraphicFrame1:
    class Meta:
        name = "CT_GraphicFrame"

    nv_graphic_frame_pr: CtGraphicFrameNonVisual = field(
        metadata={
            "name": "nvGraphicFramePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    xfrm: CtTransform2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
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
