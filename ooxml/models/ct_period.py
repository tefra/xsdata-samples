from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPeriod:
    class Meta:
        name = "CT_Period"

    val: int = field(
        default=2,
        metadata={
            "type": "Attribute",
            "min_inclusive": 2,
        },
    )
