from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.ct_wordprocessing_content_part_non_visual import (
    CtWordprocessingContentPartNonVisual,
)
from ooxml.models.st_black_white_mode import StBlackWhiteMode

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWordprocessingContentPart:
    class Meta:
        name = "CT_WordprocessingContentPart"

    nv_content_part_pr: CtWordprocessingContentPartNonVisual | None = field(
        default=None,
        metadata={
            "name": "nvContentPartPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    xfrm: CtTransform2D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    bw_mode: StBlackWhiteMode | None = field(
        default=None,
        metadata={
            "name": "bwMode",
            "type": "Attribute",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
