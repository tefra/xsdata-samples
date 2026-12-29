from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtSecondPieSize:
    class Meta:
        name = "CT_SecondPieSize"

    val: str | int = field(
        default="75%",
        metadata={
            "type": "Attribute",
        },
    )
