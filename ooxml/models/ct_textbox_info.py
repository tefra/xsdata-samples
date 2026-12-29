from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_txbx_content_2 import CtTxbxContent2

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtTextboxInfo:
    class Meta:
        name = "CT_TextboxInfo"

    txbx_content: CtTxbxContent2 = field(
        metadata={
            "name": "txbxContent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    id: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
