from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_graphic_frame_2 import CtGraphicFrame2
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import (
    CtNonVisualGroupDrawingShapeProps,
)
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_wordprocessing_content_part import (
    CtWordprocessingContentPart,
)
from ooxml.models.pic import Pic
from ooxml.models.wsp import Wsp

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWordprocessingGroup:
    class Meta:
        name = "CT_WordprocessingGroup"

    c_nv_pr: CtNonVisualDrawingProps | None = field(
        default=None,
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    c_nv_grp_sp_pr: CtNonVisualGroupDrawingShapeProps = field(
        metadata={
            "name": "cNvGrpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    grp_sp_pr: CtGroupShapeProperties = field(
        metadata={
            "name": "grpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    choice: list[
        Wsp
        | CtWordprocessingGroup
        | CtGraphicFrame2
        | Pic
        | CtWordprocessingContentPart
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
                    "name": "grpSp",
                    "type": ForwardRef("CtWordprocessingGroup"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "graphicFrame",
                    "type": CtGraphicFrame2,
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
