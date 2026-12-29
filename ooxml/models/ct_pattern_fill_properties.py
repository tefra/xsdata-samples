from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.st_preset_pattern_val import StPresetPatternVal

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPatternFillProperties:
    class Meta:
        name = "CT_PatternFillProperties"

    fg_clr: CtColor1 | None = field(
        default=None,
        metadata={
            "name": "fgClr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    bg_clr: CtColor1 | None = field(
        default=None,
        metadata={
            "name": "bgClr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    prst: StPresetPatternVal | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
