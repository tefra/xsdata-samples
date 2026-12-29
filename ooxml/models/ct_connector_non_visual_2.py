from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_non_visual_connector_properties import (
    CtNonVisualConnectorProperties,
)
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtConnectorNonVisual2:
    class Meta:
        name = "CT_ConnectorNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    c_nv_cxn_sp_pr: CtNonVisualConnectorProperties = field(
        metadata={
            "name": "cNvCxnSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
