from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtLinearShadeProperties:
    class Meta:
        name = "CT_LinearShadeProperties"

    ang: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        },
    )
    scaled: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
