from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_anchor_client_data import CtAnchorClientData
from ooxml.models.ct_connector_2 import CtConnector2
from ooxml.models.ct_graphical_object_frame_1 import CtGraphicalObjectFrame1
from ooxml.models.ct_group_shape_2 import CtGroupShape2
from ooxml.models.ct_marker_3 import CtMarker3
from ooxml.models.ct_picture_3 import CtPicture3
from ooxml.models.ct_rel_1 import CtRel1
from ooxml.models.ct_shape_4 import CtShape4
from ooxml.models.st_edit_as_1 import StEditAs1

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtTwoCellAnchor:
    class Meta:
        name = "CT_TwoCellAnchor"

    from_value: CtMarker3 = field(
        metadata={
            "name": "from",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    to: CtMarker3 = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    choice: (
        CtShape4
        | CtGroupShape2
        | CtGraphicalObjectFrame1
        | CtConnector2
        | CtPicture3
        | CtRel1
    ) = field(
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
                    "type": CtGroupShape2,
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
                {
                    "name": "contentPart",
                    "type": CtRel1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
            ),
        }
    )
    client_data: CtAnchorClientData = field(
        metadata={
            "name": "clientData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    edit_as: StEditAs1 = field(
        default=StEditAs1.TWO_CELL,
        metadata={
            "name": "editAs",
            "type": "Attribute",
        },
    )
