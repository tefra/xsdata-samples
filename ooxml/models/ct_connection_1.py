from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtConnection1:
    class Meta:
        name = "CT_Connection"

    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    idx: int = field(
        metadata={
            "type": "Attribute",
        }
    )
