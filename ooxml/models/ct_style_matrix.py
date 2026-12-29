from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_background_fill_style_list import (
    CtBackgroundFillStyleList,
)
from ooxml.models.ct_effect_style_list import CtEffectStyleList
from ooxml.models.ct_fill_style_list import CtFillStyleList
from ooxml.models.ct_line_style_list import CtLineStyleList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtStyleMatrix:
    class Meta:
        name = "CT_StyleMatrix"

    fill_style_lst: CtFillStyleList = field(
        metadata={
            "name": "fillStyleLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    ln_style_lst: CtLineStyleList = field(
        metadata={
            "name": "lnStyleLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    effect_style_lst: CtEffectStyleList = field(
        metadata={
            "name": "effectStyleLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    bg_fill_style_lst: CtBackgroundFillStyleList = field(
        metadata={
            "name": "bgFillStyleLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
