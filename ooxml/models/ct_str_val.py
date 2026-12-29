from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtStrVal:
    class Meta:
        name = "CT_StrVal"

    v: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    idx: int = field(
        metadata={
            "type": "Attribute",
        }
    )
