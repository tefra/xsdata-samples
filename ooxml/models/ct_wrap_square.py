from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_effect_extent import CtEffectExtent
from ooxml.models.st_wrap_text import StWrapText

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWrapSquare:
    class Meta:
        name = "CT_WrapSquare"

    effect_extent: CtEffectExtent | None = field(
        default=None,
        metadata={
            "name": "effectExtent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    wrap_text: StWrapText = field(
        metadata={
            "name": "wrapText",
            "type": "Attribute",
        }
    )
    dist_t: int | None = field(
        default=None,
        metadata={
            "name": "distT",
            "type": "Attribute",
        },
    )
    dist_b: int | None = field(
        default=None,
        metadata={
            "name": "distB",
            "type": "Attribute",
        },
    )
    dist_l: int | None = field(
        default=None,
        metadata={
            "name": "distL",
            "type": "Attribute",
        },
    )
    dist_r: int | None = field(
        default=None,
        metadata={
            "name": "distR",
            "type": "Attribute",
        },
    )
