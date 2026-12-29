from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_picture_non_visual_2 import CtPictureNonVisual2
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"


@dataclass(kw_only=True)
class CtPicture2:
    class Meta:
        name = "CT_Picture"

    nv_pic_pr: CtPictureNonVisual2 = field(
        metadata={
            "name": "nvPicPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    blip_fill: CtBlipFillProperties = field(
        metadata={
            "name": "blipFill",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    sp_pr: CtShapeProperties = field(
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    style: CtShapeStyle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        },
    )
    macro: str = field(
        default="",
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
