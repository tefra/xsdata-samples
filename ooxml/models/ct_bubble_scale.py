from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBubbleScale:
    class Meta:
        name = "CT_BubbleScale"

    val: str | int = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
