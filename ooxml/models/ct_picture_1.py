from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_picture_non_visual_1 import CtPictureNonVisual1
from ooxml.models.ct_shape_properties import CtShapeProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/picture"


@dataclass(kw_only=True)
class CtPicture1:
    class Meta:
        name = "CT_Picture"

    nv_pic_pr: CtPictureNonVisual1 = field(
        metadata={
            "name": "nvPicPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/picture",
        }
    )
    blip_fill: CtBlipFillProperties = field(
        metadata={
            "name": "blipFill",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/picture",
        }
    )
    sp_pr: CtShapeProperties = field(
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/picture",
        }
    )
