from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtOverlap:
    class Meta:
        name = "CT_Overlap"

    val: str | int = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
