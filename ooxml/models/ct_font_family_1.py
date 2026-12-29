from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_font_family import StFontFamily

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFontFamily1:
    class Meta:
        name = "CT_FontFamily"

    val: StFontFamily = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
