from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtRatio:
    class Meta:
        name = "CT_Ratio"

    n: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    d: int = field(
        metadata={
            "type": "Attribute",
        }
    )
