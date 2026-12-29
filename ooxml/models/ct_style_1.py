from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtStyle1:
    class Meta:
        name = "CT_Style"

    val: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 1,
            "max_inclusive": 48,
        }
    )
