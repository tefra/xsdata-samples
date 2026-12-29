from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLogBase:
    class Meta:
        name = "CT_LogBase"

    val: float = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 2.0,
            "max_inclusive": 1000.0,
        }
    )
