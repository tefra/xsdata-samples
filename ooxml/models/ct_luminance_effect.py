from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtLuminanceEffect:
    class Meta:
        name = "CT_LuminanceEffect"

    bright: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
    contrast: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
