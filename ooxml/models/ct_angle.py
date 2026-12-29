from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAngle:
    class Meta:
        name = "CT_Angle"

    val: int = field(
        metadata={
            "type": "Attribute",
        }
    )
