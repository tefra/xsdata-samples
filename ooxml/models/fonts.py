from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_fonts_list import CtFontsList

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Fonts(CtFontsList):
    class Meta:
        name = "fonts"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
