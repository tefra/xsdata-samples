from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_picture_properties import (
    CtNonVisualPictureProperties,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGvmlPictureNonVisual:
    class Meta:
        name = "CT_GvmlPictureNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    c_nv_pic_pr: CtNonVisualPictureProperties = field(
        metadata={
            "name": "cNvPicPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
