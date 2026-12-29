from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_font_1 import CtFont1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFontsList:
    class Meta:
        name = "CT_FontsList"

    font: list[CtFont1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
