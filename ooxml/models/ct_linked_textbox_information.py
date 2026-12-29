from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtLinkedTextboxInformation:
    class Meta:
        name = "CT_LinkedTextboxInformation"

    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    seq: int = field(
        metadata={
            "type": "Attribute",
        }
    )
