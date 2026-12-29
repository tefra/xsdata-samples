from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtEffectExtent:
    class Meta:
        name = "CT_EffectExtent"

    l: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    t: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    r: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    b: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
