from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDouble:
    class Meta:
        name = "CT_Double"

    val: float = field(
        metadata={
            "type": "Attribute",
        }
    )
