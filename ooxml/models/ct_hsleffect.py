from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtHsleffect:
    class Meta:
        name = "CT_HSLEffect"

    hue: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        },
    )
    sat: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
    lum: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
