from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextSpacingPoint:
    class Meta:
        name = "CT_TextSpacingPoint"

    val: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 158400,
        }
    )
