from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_font_scheme import StFontScheme

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFontScheme2:
    class Meta:
        name = "CT_FontScheme"

    val: StFontScheme = field(
        metadata={
            "type": "Attribute",
        }
    )
