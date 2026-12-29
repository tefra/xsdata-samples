from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPerspective:
    class Meta:
        name = "CT_Perspective"

    val: int = field(
        default=30,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 240,
        },
    )
