from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_hyperlink_1 import CtHyperlink1
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtNonVisualDrawingProps:
    class Meta:
        name = "CT_NonVisualDrawingProps"

    hlink_click: CtHyperlink1 | None = field(
        default=None,
        metadata={
            "name": "hlinkClick",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    hlink_hover: CtHyperlink1 | None = field(
        default=None,
        metadata={
            "name": "hlinkHover",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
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
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    descr: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    hidden: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    title: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
