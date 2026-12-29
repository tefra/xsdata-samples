from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_marker_2 import CtMarker2
from ooxml.models.ct_picture_options import CtPictureOptions
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDpt:
    class Meta:
        name = "CT_DPt"

    idx: CtUnsignedInt = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    invert_if_negative: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "invertIfNegative",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    marker: CtMarker2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    bubble3_d: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "bubble3D",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    explosion: CtUnsignedInt | None = field(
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
