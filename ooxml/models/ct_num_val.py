from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtNumVal:
    class Meta:
        name = "CT_NumVal"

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
    format_code: str | None = field(
        default=None,
        metadata={
            "name": "formatCode",
            "type": "Attribute",
        },
    )
