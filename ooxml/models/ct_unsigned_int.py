from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtUnsignedInt:
    class Meta:
        name = "CT_UnsignedInt"

    val: int = field(
        metadata={
            "type": "Attribute",
        }
    )
