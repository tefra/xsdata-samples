from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_3 import CtColor3
from ooxml.models.st_pattern_type import StPatternType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPatternFill:
    class Meta:
        name = "CT_PatternFill"

    fg_color: CtColor3 | None = field(
        default=None,
        metadata={
            "name": "fgColor",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    bg_color: CtColor3 | None = field(
        default=None,
        metadata={
            "name": "bgColor",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    pattern_type: StPatternType | None = field(
        default=None,
        metadata={
            "name": "patternType",
            "type": "Attribute",
        },
    )
