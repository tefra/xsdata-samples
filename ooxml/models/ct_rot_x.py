from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtRotX:
    class Meta:
        name = "CT_RotX"

    val: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": -90,
            "max_inclusive": 90,
        },
    )
