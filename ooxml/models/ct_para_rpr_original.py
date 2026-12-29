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
from ooxml.models.ct_track_change import CtTrackChange
from ooxml.models.ct_underline import CtUnderline
from ooxml.models.ct_vertical_align_run import CtVerticalAlignRun

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtParaRprOriginal:
    class Meta:
        name = "CT_ParaRPrOriginal"

    ins: CtTrackChange | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    del_value: CtTrackChange | None = field(
        default=None,
        metadata={
            "name": "del",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    move_from: CtTrackChange | None = field(
        default=None,
        metadata={
            "name": "moveFrom",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    move_to: CtTrackChange | None = field(
        default=None,
        metadata={
            "name": "moveTo",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: list[
        CtString2
        | CtFonts1
        | CtParaRprOriginal.B
        | CtParaRprOriginal.BCs
        | CtParaRprOriginal.I
        | CtParaRprOriginal.ICs
        | CtParaRprOriginal.Caps
        | CtParaRprOriginal.SmallCaps
        | CtParaRprOriginal.Strike
        | CtParaRprOriginal.Dstrike
        | CtParaRprOriginal.Outline
        | CtParaRprOriginal.Shadow
        | CtParaRprOriginal.Emboss
        | CtParaRprOriginal.Imprint
        | CtParaRprOriginal.NoProof
        | CtParaRprOriginal.SnapToGrid
        | CtParaRprOriginal.Vanish
        | CtParaRprOriginal.WebHidden
        | CtColor2
        | CtSignedTwipsMeasure
        | CtTextScale
        | CtParaRprOriginal.Kern
        | CtSignedHpsMeasure
        | CtParaRprOriginal.Sz
        | CtParaRprOriginal.SzCs
        | CtHighlight
        | CtUnderline
        | CtTextEffect
        | CtBorder1
        | CtShd
        | CtFitText
        | CtVerticalAlignRun
        | CtParaRprOriginal.Rtl
        | CtParaRprOriginal.Cs
        | CtEm
        | CtLanguage
        | CtEastAsianLayout
        | CtParaRprOriginal.SpecVanish
        | CtParaRprOriginal.OMath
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
                    "type": ForwardRef("CtParaRprOriginal.B"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bCs",
                    "type": ForwardRef("CtParaRprOriginal.BCs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "i",
                    "type": ForwardRef("CtParaRprOriginal.I"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "iCs",
                    "type": ForwardRef("CtParaRprOriginal.ICs"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "caps",
                    "type": ForwardRef("CtParaRprOriginal.Caps"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "smallCaps",
                    "type": ForwardRef("CtParaRprOriginal.SmallCaps"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "strike",
                    "type": ForwardRef("CtParaRprOriginal.Strike"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dstrike",
                    "type": ForwardRef("CtParaRprOriginal.Dstrike"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "outline",
                    "type": ForwardRef("CtParaRprOriginal.Outline"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "shadow",
                    "type": ForwardRef("CtParaRprOriginal.Shadow"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "emboss",
                    "type": ForwardRef("CtParaRprOriginal.Emboss"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "imprint",
                    "type": ForwardRef("CtParaRprOriginal.Imprint"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "noProof",
                    "type": ForwardRef("CtParaRprOriginal.NoProof"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "snapToGrid",
                    "type": ForwardRef("CtParaRprOriginal.SnapToGrid"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "vanish",
                    "type": ForwardRef("CtParaRprOriginal.Vanish"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "webHidden",
                    "type": ForwardRef("CtParaRprOriginal.WebHidden"),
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
                    "type": ForwardRef("CtParaRprOriginal.Kern"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "position",
                    "type": CtSignedHpsMeasure,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sz",
                    "type": ForwardRef("CtParaRprOriginal.Sz"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "szCs",
                    "type": ForwardRef("CtParaRprOriginal.SzCs"),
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
                    "type": ForwardRef("CtParaRprOriginal.Rtl"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cs",
                    "type": ForwardRef("CtParaRprOriginal.Cs"),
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
                    "type": ForwardRef("CtParaRprOriginal.SpecVanish"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "oMath",
                    "type": ForwardRef("CtParaRprOriginal.OMath"),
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
