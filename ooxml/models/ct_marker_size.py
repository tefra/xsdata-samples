from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtMarkerSize:
    class Meta:
        name = "CT_MarkerSize"

    val: int = field(
        default=5,
        metadata={
            "type": "Attribute",
            "min_inclusive": 2,
            "max_inclusive": 72,
        },
    )
