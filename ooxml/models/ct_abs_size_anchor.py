from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_connector_1 import CtConnector1
from ooxml.models.ct_graphic_frame_1 import CtGraphicFrame1
from ooxml.models.ct_group_shape_1 import CtGroupShape1
from ooxml.models.ct_marker_1 import CtMarker1
from ooxml.models.ct_picture_2 import CtPicture2
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_shape_2 import CtShape2

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"


@dataclass(kw_only=True)
class CtAbsSizeAnchor:
    class Meta:
        name = "CT_AbsSizeAnchor"

    from_value: CtMarker1 = field(
        metadata={
            "name": "from",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    ext: CtPositiveSize2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
        }
    )
    choice: (
        CtShape2 | CtGroupShape1 | CtGraphicFrame1 | CtConnector1 | CtPicture2
    ) = field(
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
                    "type": CtGroupShape1,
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
        }
    )
