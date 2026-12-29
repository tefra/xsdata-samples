from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_shape_non_visual_2 import CtShapeNonVisual2
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle
from ooxml.models.ct_text_body import CtTextBody

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtShape4:
    class Meta:
        name = "CT_Shape"

    nv_sp_pr: CtShapeNonVisual2 = field(
        metadata={
            "name": "nvSpPr",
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
    tx_body: CtTextBody | None = field(
        default=None,
        metadata={
            "name": "txBody",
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
    textlink: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    f_locks_text: bool = field(
        default=True,
        metadata={
            "name": "fLocksText",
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
