from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_effect_extent import CtEffectExtent

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWrapTopBottom:
    class Meta:
        name = "CT_WrapTopBottom"

    effect_extent: CtEffectExtent | None = field(
        default=None,
        metadata={
            "name": "effectExtent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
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
