from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_text_autonumber_bullet import CtTextAutonumberBullet
from ooxml.models.ct_text_blip_bullet import CtTextBlipBullet
from ooxml.models.ct_text_bullet_color_follow_text import (
    CtTextBulletColorFollowText,
)
from ooxml.models.ct_text_bullet_size_follow_text import (
    CtTextBulletSizeFollowText,
)
from ooxml.models.ct_text_bullet_size_percent import CtTextBulletSizePercent
from ooxml.models.ct_text_bullet_size_point import CtTextBulletSizePoint
from ooxml.models.ct_text_bullet_typeface_follow_text import (
    CtTextBulletTypefaceFollowText,
)
from ooxml.models.ct_text_char_bullet import CtTextCharBullet
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_font import CtTextFont
from ooxml.models.ct_text_no_bullet import CtTextNoBullet
from ooxml.models.ct_text_spacing import CtTextSpacing
from ooxml.models.ct_text_tab_stop_list import CtTextTabStopList
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_font_align_type import StTextFontAlignType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextParagraphProperties:
    class Meta:
        name = "CT_TextParagraphProperties"

    ln_spc: CtTextSpacing | None = field(
        default=None,
        metadata={
            "name": "lnSpc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    spc_bef: CtTextSpacing | None = field(
        default=None,
        metadata={
            "name": "spcBef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    spc_aft: CtTextSpacing | None = field(
        default=None,
        metadata={
            "name": "spcAft",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    bu_clr_tx_or_bu_clr: CtTextBulletColorFollowText | CtColor1 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "buClrTx",
                    "type": CtTextBulletColorFollowText,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "buClr",
                    "type": CtColor1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    bu_sz_tx_or_bu_sz_pct_or_bu_sz_pts: (
        CtTextBulletSizeFollowText
        | CtTextBulletSizePercent
        | CtTextBulletSizePoint
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "buSzTx",
                    "type": CtTextBulletSizeFollowText,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "buSzPct",
                    "type": CtTextBulletSizePercent,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "buSzPts",
                    "type": CtTextBulletSizePoint,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    bu_font_tx_or_bu_font: (
        CtTextBulletTypefaceFollowText | CtTextFont | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "buFontTx",
                    "type": CtTextBulletTypefaceFollowText,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "buFont",
                    "type": CtTextFont,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    choice: (
        CtTextNoBullet
        | CtTextAutonumberBullet
        | CtTextCharBullet
        | CtTextBlipBullet
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "buNone",
                    "type": CtTextNoBullet,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "buAutoNum",
                    "type": CtTextAutonumberBullet,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "buChar",
                    "type": CtTextCharBullet,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "buBlip",
                    "type": CtTextBlipBullet,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    tab_lst: CtTextTabStopList | None = field(
        default=None,
        metadata={
            "name": "tabLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    def_rpr: CtTextCharacterProperties | None = field(
        default=None,
        metadata={
            "name": "defRPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    mar_l: int | None = field(
        default=None,
        metadata={
            "name": "marL",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 51206400,
        },
    )
    mar_r: int | None = field(
        default=None,
        metadata={
            "name": "marR",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 51206400,
        },
    )
    lvl: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 8,
        },
    )
    indent: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": -51206400,
            "max_inclusive": 51206400,
        },
    )
    algn: StTextAlignType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    def_tab_sz: int | str | None = field(
        default=None,
        metadata={
            "name": "defTabSz",
            "type": "Attribute",
        },
    )
    rtl: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ea_ln_brk: bool | None = field(
        default=None,
        metadata={
            "name": "eaLnBrk",
            "type": "Attribute",
        },
    )
    font_algn: StTextFontAlignType | None = field(
        default=None,
        metadata={
            "name": "fontAlgn",
            "type": "Attribute",
        },
    )
    latin_ln_brk: bool | None = field(
        default=None,
        metadata={
            "name": "latinLnBrk",
            "type": "Attribute",
        },
    )
    hanging_punct: bool | None = field(
        default=None,
        metadata={
            "name": "hangingPunct",
            "type": "Attribute",
        },
    )
