from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_embedded_font_list_entry import CtEmbeddedFontListEntry

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtEmbeddedFontList:
    class Meta:
        name = "CT_EmbeddedFontList"

    embedded_font: list[CtEmbeddedFontListEntry] = field(
        default_factory=list,
        metadata={
            "name": "embeddedFont",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
