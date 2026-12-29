from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_linked_textbox_information import (
    CtLinkedTextboxInformation,
)
from ooxml.models.ct_non_visual_connector_properties import (
    CtNonVisualConnectorProperties,
)
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import (
    CtNonVisualDrawingShapeProps,
)
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_textbox_info import CtTextboxInfo

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWordprocessingShape:
    class Meta:
        name = "CT_WordprocessingShape"

    c_nv_pr: CtNonVisualDrawingProps | None = field(
        default=None,
        metadata={
            "name": "cNvPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    c_nv_sp_pr_or_c_nv_cn_pr: (
        CtNonVisualDrawingShapeProps | CtNonVisualConnectorProperties
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "cNvSpPr",
                    "type": CtNonVisualDrawingShapeProps,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "cNvCnPr",
                    "type": CtNonVisualConnectorProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
            ),
        }
    )
    sp_pr: CtShapeProperties = field(
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    style: CtShapeStyle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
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
    txbx_or_linked_txbx: CtTextboxInfo | CtLinkedTextboxInformation | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "txbx",
                        "type": CtTextboxInfo,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                    },
                    {
                        "name": "linkedTxbx",
                        "type": CtLinkedTextboxInformation,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                    },
                ),
            },
        )
    )
    body_pr: CtTextBodyProperties = field(
        metadata={
            "name": "bodyPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    normal_east_asian_flow: bool = field(
        default=False,
        metadata={
            "name": "normalEastAsianFlow",
            "type": "Attribute",
        },
    )
