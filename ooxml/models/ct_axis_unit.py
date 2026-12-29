from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtAxisUnit:
    class Meta:
        name = "CT_AxisUnit"

    val: float = field(
        metadata={
            "type": "Attribute",
            "min_exclusive": 0.0,
        }
    )
