from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_background_formatting import CtBackgroundFormatting
from ooxml.models.ct_graphic_frame_2 import CtGraphicFrame2
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_whole_e2o_formatting import CtWholeE2OFormatting
from ooxml.models.ct_wordprocessing_content_part import (
    CtWordprocessingContentPart,
)
from ooxml.models.pic import Pic
from ooxml.models.wgp import Wgp
from ooxml.models.wsp import Wsp

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWordprocessingCanvas:
    class Meta:
        name = "CT_WordprocessingCanvas"

    bg: CtBackgroundFormatting | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    whole: CtWholeE2OFormatting | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    choice: list[
        Wsp | Pic | CtWordprocessingContentPart | Wgp | CtGraphicFrame2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "wsp",
                    "type": Wsp,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "pic",
                    "type": Pic,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/picture",
                },
                {
                    "name": "contentPart",
                    "type": CtWordprocessingContentPart,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "wgp",
                    "type": Wgp,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "graphicFrame",
                    "type": CtGraphicFrame2,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
            ),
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
