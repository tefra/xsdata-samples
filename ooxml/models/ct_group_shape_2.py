from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_connector_2 import CtConnector2
from ooxml.models.ct_graphical_object_frame_1 import CtGraphicalObjectFrame1
from ooxml.models.ct_group_shape_non_visual_2 import CtGroupShapeNonVisual2
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_picture_3 import CtPicture3
from ooxml.models.ct_shape_4 import CtShape4

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtGroupShape2:
    class Meta:
        name = "CT_GroupShape"

    nv_grp_sp_pr: CtGroupShapeNonVisual2 = field(
        metadata={
            "name": "nvGrpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    grp_sp_pr: CtGroupShapeProperties = field(
        metadata={
            "name": "grpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    choice: list[
        CtShape4
        | CtGroupShape2
        | CtGraphicalObjectFrame1
        | CtConnector2
        | CtPicture3
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sp",
                    "type": CtShape4,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
                {
                    "name": "grpSp",
                    "type": ForwardRef("CtGroupShape2"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
                {
                    "name": "graphicFrame",
                    "type": CtGraphicalObjectFrame1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
                {
                    "name": "cxnSp",
                    "type": CtConnector2,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
                {
                    "name": "pic",
                    "type": CtPicture3,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
            ),
        },
    )
