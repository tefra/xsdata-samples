from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_border_1 import CtBorder1
from ooxml.models.ct_color_2 import CtColor2
from ooxml.models.ct_east_asian_layout import CtEastAsianLayout
from ooxml.models.ct_em import CtEm
from ooxml.models.ct_fit_text import CtFitText
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_highlight import CtHighlight
from ooxml.models.ct_hps_measure import CtHpsMeasure
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_shd import CtShd
from ooxml.models.ct_signed_hps_measure import CtSignedHpsMeasure
from ooxml.models.ct_signed_twips_measure import CtSignedTwipsMeasure
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_text_effect import CtTextEffect
from ooxml.models.ct_text_scale import CtTextScale
from ooxml.models.ct_underline import CtUnderline
from ooxml.models.ct_vertical_align_run import CtVerticalAlignRun

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtRprOriginal:
    class Meta:
        name = "CT_RPrOriginal"

    choice: list[
        CtString2
        | CtFonts1
        | CtRprOriginal.B
        | CtRprOriginal.BCs
        | CtRprOriginal.I
        | CtRprOriginal.ICs
        | CtRprOriginal.Caps
        | CtRprOriginal.SmallCaps
        | CtRprOriginal.Strike
        | CtRprOriginal.Dstrike
        | CtRprOriginal.Outline
        | CtRprOriginal.Shadow
        | CtRprOriginal.Emboss
        | CtRprOriginal.Imprint
        | CtRprOriginal.NoProof
        | CtRprOriginal.SnapToGrid
        | CtRprOriginal.Vanish
        | CtRprOriginal.WebHidden
        | CtColor2
        | CtSignedTwipsMeasure
        | CtTextScale
        | CtRprOriginal.Kern
        | CtSignedHpsMeasure
        | CtRprOriginal.Sz
        | CtRprOriginal.SzCs
        | CtHighlight
        | CtUnderline
        | CtTextEffect
        | CtBorder1
        | CtShd
        | CtFitText
        | CtVerticalAlignRun
        | CtRprOriginal.Rtl
        | CtRprOriginal.Cs
        | CtEm
        | CtLanguage
        | CtEastAsianLayout
        | CtRprOriginal.SpecVanish
        | CtRprOriginal.OMath
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "rStyle",
                    "type": CtString2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "rFonts",
                    "type": CtFonts1,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "b",
                    "type": ForwardRef("CtRprOriginal.B"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bCs",
                    "type": ForwardRef("CtRprOriginal.BCs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "i",
                    "type": ForwardRef("CtRprOriginal.I"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "iCs",
                    "type": ForwardRef("CtRprOriginal.ICs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "caps",
                    "type": ForwardRef("CtRprOriginal.Caps"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smallCaps",
                    "type": ForwardRef("CtRprOriginal.SmallCaps"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "strike",
                    "type": ForwardRef("CtRprOriginal.Strike"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dstrike",
                    "type": ForwardRef("CtRprOriginal.Dstrike"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "outline",
                    "type": ForwardRef("CtRprOriginal.Outline"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "shadow",
                    "type": ForwardRef("CtRprOriginal.Shadow"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "emboss",
                    "type": ForwardRef("CtRprOriginal.Emboss"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "imprint",
                    "type": ForwardRef("CtRprOriginal.Imprint"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "noProof",
                    "type": ForwardRef("CtRprOriginal.NoProof"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "snapToGrid",
                    "type": ForwardRef("CtRprOriginal.SnapToGrid"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "vanish",
                    "type": ForwardRef("CtRprOriginal.Vanish"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "webHidden",
                    "type": ForwardRef("CtRprOriginal.WebHidden"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "color",
                    "type": CtColor2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "spacing",
                    "type": CtSignedTwipsMeasure,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "w",
                    "type": CtTextScale,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "kern",
                    "type": ForwardRef("CtRprOriginal.Kern"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "position",
                    "type": CtSignedHpsMeasure,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sz",
                    "type": ForwardRef("CtRprOriginal.Sz"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "szCs",
                    "type": ForwardRef("CtRprOriginal.SzCs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "highlight",
                    "type": CtHighlight,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "u",
                    "type": CtUnderline,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "effect",
                    "type": CtTextEffect,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bdr",
                    "type": CtBorder1,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "shd",
                    "type": CtShd,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "fitText",
                    "type": CtFitText,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "vertAlign",
                    "type": CtVerticalAlignRun,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "rtl",
                    "type": ForwardRef("CtRprOriginal.Rtl"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cs",
                    "type": ForwardRef("CtRprOriginal.Cs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "em",
                    "type": CtEm,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "lang",
                    "type": CtLanguage,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "eastAsianLayout",
                    "type": CtEastAsianLayout,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "specVanish",
                    "type": ForwardRef("CtRprOriginal.SpecVanish"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMath",
                    "type": ForwardRef("CtRprOriginal.OMath"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class B(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class BCs(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class I(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class ICs(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Caps(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class SmallCaps(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Strike(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Dstrike(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Outline(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Shadow(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Emboss(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Imprint(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class NoProof(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class SnapToGrid(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Vanish(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class WebHidden(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Kern(CtHpsMeasure):
        pass

    @dataclass(kw_only=True)
    class Sz(CtHpsMeasure):
        pass

    @dataclass(kw_only=True)
    class SzCs(CtHpsMeasure):
        pass

    @dataclass(kw_only=True)
    class Rtl(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class Cs(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class SpecVanish(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class OMath(CtOnOff2):
        pass
