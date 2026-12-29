from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtGapAmount:
    class Meta:
        name = "CT_GapAmount"

    val: str | int = field(
        default="150%",
        metadata={
            "type": "Attribute",
        },
    )
