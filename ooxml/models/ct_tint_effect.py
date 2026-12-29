from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTintEffect:
    class Meta:
        name = "CT_TintEffect"

    hue: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        },
    )
    amt: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
