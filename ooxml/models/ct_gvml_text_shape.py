from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_gvml_use_shape_rectangle import CtGvmlUseShapeRectangle
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_transform2_d import CtTransform2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGvmlTextShape:
    class Meta:
        name = "CT_GvmlTextShape"

    tx_body: CtTextBody = field(
        metadata={
            "name": "txBody",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    use_sp_rect_or_xfrm: CtGvmlUseShapeRectangle | CtTransform2D = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "useSpRect",
                    "type": CtGvmlUseShapeRectangle,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "xfrm",
                    "type": CtTransform2D,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
