from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFontFamily2:
    class Meta:
        name = "CT_FontFamily"

    val: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 14,
        }
    )
