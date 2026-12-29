from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_font_2 import CtFont2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFonts2:
    class Meta:
        name = "CT_Fonts"

    font: list[CtFont2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
