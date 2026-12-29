from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLblOffset:
    class Meta:
        name = "CT_LblOffset"

    val: str | int = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
