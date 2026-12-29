from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_scheme import CtColorScheme
from ooxml.models.ct_font_scheme_1 import CtFontScheme1
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_style_matrix import CtStyleMatrix

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtBaseStyles:
    class Meta:
        name = "CT_BaseStyles"

    clr_scheme: CtColorScheme = field(
        metadata={
            "name": "clrScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    font_scheme: CtFontScheme1 = field(
        metadata={
            "name": "fontScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    fmt_scheme: CtStyleMatrix = field(
        metadata={
            "name": "fmtScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
