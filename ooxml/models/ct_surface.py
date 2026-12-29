from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_picture_options import CtPictureOptions
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_thickness import CtThickness

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtSurface:
    class Meta:
        name = "CT_Surface"

    thickness: CtThickness | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    sp_pr: CtShapeProperties | None = field(
        default=None,
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    picture_options: CtPictureOptions | None = field(
        default=None,
        metadata={
            "name": "pictureOptions",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ext_lst: CtExtensionList1 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
