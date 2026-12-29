from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_scheme import CtColorScheme
from ooxml.models.ct_font_scheme_1 import CtFontScheme1
from ooxml.models.ct_style_matrix import CtStyleMatrix

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtBaseStylesOverride:
    class Meta:
        name = "CT_BaseStylesOverride"

    clr_scheme: CtColorScheme | None = field(
        default=None,
        metadata={
            "name": "clrScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    font_scheme: CtFontScheme1 | None = field(
        default=None,
        metadata={
            "name": "fontScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    fmt_scheme: CtStyleMatrix | None = field(
        default=None,
        metadata={
            "name": "fmtScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
