from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_scene3_d import CtScene3D
from ooxml.models.ct_shape3_d import CtShape3D
from ooxml.models.ct_shape_style import CtShapeStyle
from ooxml.models.ct_text_props import CtTextProps

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtStyleLabel:
    class Meta:
        name = "CT_StyleLabel"

    scene3d: CtScene3D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    sp3d: CtShape3D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    tx_pr: CtTextProps | None = field(
        default=None,
        metadata={
            "name": "txPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    style: CtShapeStyle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
