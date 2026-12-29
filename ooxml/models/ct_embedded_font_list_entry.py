from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_embedded_font_data_id import CtEmbeddedFontDataId
from ooxml.models.ct_text_font import CtTextFont

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtEmbeddedFontListEntry:
    class Meta:
        name = "CT_EmbeddedFontListEntry"

    font: CtTextFont = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    regular: CtEmbeddedFontDataId | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    bold: CtEmbeddedFontDataId | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    italic: CtEmbeddedFontDataId | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    bold_italic: CtEmbeddedFontDataId | None = field(
        default=None,
        metadata={
            "name": "boldItalic",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
