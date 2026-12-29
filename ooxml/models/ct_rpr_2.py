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
from ooxml.models.ct_rpr_change import CtRprChange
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
class CtRpr2:
    class Meta:
        name = "CT_RPr"

    choice: list[
        CtString2
        | CtFonts1
        | CtRpr2.B
        | CtRpr2.BCs
        | CtRpr2.I
        | CtRpr2.ICs
        | CtRpr2.Caps
        | CtRpr2.SmallCaps
        | CtRpr2.Strike
        | CtRpr2.Dstrike
        | CtRpr2.Outline
        | CtRpr2.Shadow
        | CtRpr2.Emboss
        | CtRpr2.Imprint
        | CtRpr2.NoProof
        | CtRpr2.SnapToGrid
        | CtRpr2.Vanish
        | CtRpr2.WebHidden
        | CtColor2
        | CtSignedTwipsMeasure
        | CtTextScale
        | CtRpr2.Kern
        | CtSignedHpsMeasure
        | CtRpr2.Sz
        | CtRpr2.SzCs
        | CtHighlight
        | CtUnderline
        | CtTextEffect
        | CtBorder1
        | CtShd
        | CtFitText
        | CtVerticalAlignRun
        | CtRpr2.Rtl
        | CtRpr2.Cs
        | CtEm
        | CtLanguage
        | CtEastAsianLayout
        | CtRpr2.SpecVanish
        | CtRpr2.OMath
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
                    "type": ForwardRef("CtRpr2.B"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bCs",
                    "type": ForwardRef("CtRpr2.BCs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "i",
                    "type": ForwardRef("CtRpr2.I"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "iCs",
                    "type": ForwardRef("CtRpr2.ICs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "caps",
                    "type": ForwardRef("CtRpr2.Caps"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smallCaps",
                    "type": ForwardRef("CtRpr2.SmallCaps"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "strike",
                    "type": ForwardRef("CtRpr2.Strike"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dstrike",
                    "type": ForwardRef("CtRpr2.Dstrike"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "outline",
                    "type": ForwardRef("CtRpr2.Outline"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "shadow",
                    "type": ForwardRef("CtRpr2.Shadow"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "emboss",
                    "type": ForwardRef("CtRpr2.Emboss"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "imprint",
                    "type": ForwardRef("CtRpr2.Imprint"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "noProof",
                    "type": ForwardRef("CtRpr2.NoProof"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "snapToGrid",
                    "type": ForwardRef("CtRpr2.SnapToGrid"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "vanish",
                    "type": ForwardRef("CtRpr2.Vanish"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "webHidden",
                    "type": ForwardRef("CtRpr2.WebHidden"),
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
                    "type": ForwardRef("CtRpr2.Kern"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "position",
                    "type": CtSignedHpsMeasure,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sz",
                    "type": ForwardRef("CtRpr2.Sz"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "szCs",
                    "type": ForwardRef("CtRpr2.SzCs"),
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
                    "type": ForwardRef("CtRpr2.Rtl"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cs",
                    "type": ForwardRef("CtRpr2.Cs"),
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
                    "type": ForwardRef("CtRpr2.SpecVanish"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMath",
                    "type": ForwardRef("CtRpr2.OMath"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    r_pr_change: CtRprChange | None = field(
        default=None,
        metadata={
            "name": "rPrChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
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
