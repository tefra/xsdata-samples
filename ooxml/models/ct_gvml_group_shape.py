from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_gvml_connector import CtGvmlConnector
from ooxml.models.ct_gvml_graphical_object_frame import (
    CtGvmlGraphicalObjectFrame,
)
from ooxml.models.ct_gvml_group_shape_non_visual import (
    CtGvmlGroupShapeNonVisual,
)
from ooxml.models.ct_gvml_picture import CtGvmlPicture
from ooxml.models.ct_gvml_shape import CtGvmlShape
from ooxml.models.ct_gvml_text_shape import CtGvmlTextShape
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGvmlGroupShape:
    class Meta:
        name = "CT_GvmlGroupShape"

    nv_grp_sp_pr: CtGvmlGroupShapeNonVisual = field(
        metadata={
            "name": "nvGrpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    grp_sp_pr: CtGroupShapeProperties = field(
        metadata={
            "name": "grpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    choice: list[
        CtGvmlTextShape
        | CtGvmlShape
        | CtGvmlConnector
        | CtGvmlPicture
        | CtGvmlGraphicalObjectFrame
        | CtGvmlGroupShape
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "txSp",
                    "type": CtGvmlTextShape,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "sp",
                    "type": CtGvmlShape,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "cxnSp",
                    "type": CtGvmlConnector,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "pic",
                    "type": CtGvmlPicture,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "graphicFrame",
                    "type": CtGvmlGraphicalObjectFrame,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grpSp",
                    "type": ForwardRef("CtGvmlGroupShape"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
