from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_embedded_wavaudio_file import CtEmbeddedWavaudioFile
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtHyperlink1:
    class Meta:
        name = "CT_Hyperlink"

    snd: CtEmbeddedWavaudioFile | None = field(
        default=None,
        metadata={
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
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    invalid_url: str = field(
        default="",
        metadata={
            "name": "invalidUrl",
            "type": "Attribute",
        },
    )
    action: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    tgt_frame: str = field(
        default="",
        metadata={
            "name": "tgtFrame",
            "type": "Attribute",
        },
    )
    tooltip: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    history: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    highlight_click: bool = field(
        default=False,
        metadata={
            "name": "highlightClick",
            "type": "Attribute",
        },
    )
    end_snd: bool = field(
        default=False,
        metadata={
            "name": "endSnd",
            "type": "Attribute",
        },
    )
