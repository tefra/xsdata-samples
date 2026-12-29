from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_connector_1 import CtConnector1
from ooxml.models.ct_graphic_frame_1 import CtGraphicFrame1
from ooxml.models.ct_group_shape_non_visual_1 import CtGroupShapeNonVisual1
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_picture_2 import CtPicture2
from ooxml.models.ct_shape_2 import CtShape2

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"


@dataclass(kw_only=True)
class CtGroupShape1:
    class Meta:
        name = "CT_GroupShape"

    nv_grp_sp_pr: CtGroupShapeNonVisual1 = field(
        metadata={
            "name": "nvGrpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    grp_sp_pr: CtGroupShapeProperties = field(
        metadata={
            "name": "grpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    choice: list[
        CtShape2 | CtGroupShape1 | CtGraphicFrame1 | CtConnector1 | CtPicture2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sp",
                    "type": CtShape2,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
                },
                {
                    "name": "grpSp",
                    "type": ForwardRef("CtGroupShape1"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
                },
                {
                    "name": "graphicFrame",
                    "type": CtGraphicFrame1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
                },
                {
                    "name": "cxnSp",
                    "type": CtConnector1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
                },
                {
                    "name": "pic",
                    "type": CtPicture2,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
                },
            ),
        },
    )
