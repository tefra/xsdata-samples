from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtHoleSize:
    class Meta:
        name = "CT_HoleSize"

    val: str | int = field(
        default="10%",
        metadata={
            "type": "Attribute",
        },
    )
