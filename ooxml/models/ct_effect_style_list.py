from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_effect_style_item import CtEffectStyleItem

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtEffectStyleList:
    class Meta:
        name = "CT_EffectStyleList"

    effect_style: list[CtEffectStyleItem] = field(
        default_factory=list,
        metadata={
            "name": "effectStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
            "min_occurs": 3,
        },
    )
