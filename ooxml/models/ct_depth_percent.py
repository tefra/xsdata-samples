from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDepthPercent:
    class Meta:
        name = "CT_DepthPercent"

    val: str | int = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
