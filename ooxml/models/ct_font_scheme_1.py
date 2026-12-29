from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_font_collection import CtFontCollection
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtFontScheme1:
    class Meta:
        name = "CT_FontScheme"

    major_font: CtFontCollection = field(
        metadata={
            "name": "majorFont",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    minor_font: CtFontCollection = field(
        metadata={
            "name": "minorFont",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
