from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBoolean2:
    class Meta:
        name = "CT_Boolean"

    val: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
