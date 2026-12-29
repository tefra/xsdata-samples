from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextBulletSizePoint:
    class Meta:
        name = "CT_TextBulletSizePoint"

    val: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 100,
            "max_inclusive": 400000,
        }
    )
