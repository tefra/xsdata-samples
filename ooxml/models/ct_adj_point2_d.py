from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAdjPoint2D:
    class Meta:
        name = "CT_AdjPoint2D"

    x: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    y: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
