from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_connector_non_visual_2 import CtConnectorNonVisual2
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtConnector2:
    class Meta:
        name = "CT_Connector"

    nv_cxn_sp_pr: CtConnectorNonVisual2 = field(
        metadata={
            "name": "nvCxnSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    sp_pr: CtShapeProperties = field(
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    style: CtShapeStyle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        },
    )
    macro: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    f_published: bool = field(
        default=False,
        metadata={
            "name": "fPublished",
            "type": "Attribute",
        },
    )
