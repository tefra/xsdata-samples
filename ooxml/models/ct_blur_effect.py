from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtBlurEffect:
    class Meta:
        name = "CT_BlurEffect"

    rad: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    grow: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
