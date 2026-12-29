from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_gvml_graphic_frame_non_visual import (
    CtGvmlGraphicFrameNonVisual,
)
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGvmlGraphicalObjectFrame:
    class Meta:
        name = "CT_GvmlGraphicalObjectFrame"

    nv_graphic_frame_pr: CtGvmlGraphicFrameNonVisual = field(
        metadata={
            "name": "nvGraphicFramePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    graphic: Graphic = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    xfrm: CtTransform2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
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
