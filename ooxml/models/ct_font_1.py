from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_charset import CtCharset
from ooxml.models.ct_font_family_1 import CtFontFamily1
from ooxml.models.ct_font_rel import CtFontRel
from ooxml.models.ct_font_sig import CtFontSig
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_panose import CtPanose
from ooxml.models.ct_pitch import CtPitch
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFont1:
    class Meta:
        name = "CT_Font"

    alt_name: CtString2 | None = field(
        default=None,
        metadata={
            "name": "altName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    panose1: CtPanose | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    charset: CtCharset | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    family: CtFontFamily1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    not_true_type: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "notTrueType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    pitch: CtPitch | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    sig: CtFontSig | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    embed_regular: CtFontRel | None = field(
        default=None,
        metadata={
            "name": "embedRegular",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    embed_bold: CtFontRel | None = field(
        default=None,
        metadata={
            "name": "embedBold",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    embed_italic: CtFontRel | None = field(
        default=None,
        metadata={
            "name": "embedItalic",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    embed_bold_italic: CtFontRel | None = field(
        default=None,
        metadata={
            "name": "embedBoldItalic",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
