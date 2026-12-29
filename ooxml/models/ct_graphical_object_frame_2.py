from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_graphical_object_frame_non_visual_2 import (
    CtGraphicalObjectFrameNonVisual2,
)
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic
from ooxml.models.st_black_white_mode import StBlackWhiteMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtGraphicalObjectFrame2:
    class Meta:
        name = "CT_GraphicalObjectFrame"

    nv_graphic_frame_pr: CtGraphicalObjectFrameNonVisual2 = field(
        metadata={
            "name": "nvGraphicFramePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    xfrm: CtTransform2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    graphic: Graphic = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    bw_mode: StBlackWhiteMode | None = field(
        default=None,
        metadata={
            "name": "bwMode",
            "type": "Attribute",
        },
    )
