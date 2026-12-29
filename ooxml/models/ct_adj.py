from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtAdj:
    class Meta:
        name = "CT_Adj"

    idx: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 1,
        }
    )
    val: float = field(
        metadata={
            "type": "Attribute",
        }
    )
