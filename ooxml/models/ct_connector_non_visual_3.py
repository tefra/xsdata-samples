from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_application_non_visual_drawing_props import (
    CtApplicationNonVisualDrawingProps,
)
from ooxml.models.ct_non_visual_connector_properties import (
    CtNonVisualConnectorProperties,
)
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtConnectorNonVisual3:
    class Meta:
        name = "CT_ConnectorNonVisual"

    c_nv_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    c_nv_cxn_sp_pr: CtNonVisualConnectorProperties = field(
        metadata={
            "name": "cNvCxnSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    nv_pr: CtApplicationNonVisualDrawingProps = field(
        metadata={
            "name": "nvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
