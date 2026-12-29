from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_picture_non_visual_3 import CtPictureNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtPicture3:
    class Meta:
        name = "CT_Picture"

    nv_pic_pr: CtPictureNonVisual3 = field(
        metadata={
            "name": "nvPicPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    blip_fill: CtBlipFillProperties = field(
        metadata={
            "name": "blipFill",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    sp_pr: CtShapeProperties = field(
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    style: CtShapeStyle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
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
