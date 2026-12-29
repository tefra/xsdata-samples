from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import (
    CtBlipFillProperties,
    CtEffectContainer,
)
from ooxml.models.ct_boolean_1 import CtBoolean1
from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_group_fill_properties import CtGroupFillProperties
from ooxml.models.ct_hyperlink_1 import CtHyperlink1
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_pattern_fill_properties import CtPatternFillProperties
from ooxml.models.ct_solid_color_fill_properties import (
    CtSolidColorFillProperties,
)
from ooxml.models.ct_text_font import CtTextFont
from ooxml.models.ct_text_underline_fill_follow_text import (
    CtTextUnderlineFillFollowText,
)
from ooxml.models.ct_text_underline_fill_group_wrapper import (
    CtTextUnderlineFillGroupWrapper,
)
from ooxml.models.ct_text_underline_line_follow_text import (
    CtTextUnderlineLineFollowText,
)
from ooxml.models.st_text_caps_type import StTextCapsType
from ooxml.models.st_text_strike_type import StTextStrikeType
from ooxml.models.st_text_underline_type import StTextUnderlineType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextCharacterProperties:
    class Meta:
        name = "CT_TextCharacterProperties"

    ln: CtLineProperties | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    choice: (
        CtNoFillProperties
        | CtSolidColorFillProperties
        | CtGradientFillProperties
        | CtBlipFillProperties
        | CtPatternFillProperties
        | CtGroupFillProperties
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "noFill",
                    "type": CtNoFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "solidFill",
                    "type": CtSolidColorFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "gradFill",
                    "type": CtGradientFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blipFill",
                    "type": CtBlipFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "pattFill",
                    "type": CtPatternFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grpFill",
                    "type": CtGroupFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    effect_lst_or_effect_dag: CtEffectList | CtEffectContainer | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "effectLst",
                    "type": CtEffectList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "effectDag",
                    "type": CtEffectContainer,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    highlight: CtColor1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    u_ln_tx_or_u_ln: (
        CtTextUnderlineLineFollowText | CtLineProperties | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "uLnTx",
                    "type": CtTextUnderlineLineFollowText,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "uLn",
                    "type": CtLineProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    u_fill_tx_or_u_fill: (
        CtTextUnderlineFillFollowText | CtTextUnderlineFillGroupWrapper | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "uFillTx",
                    "type": CtTextUnderlineFillFollowText,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "uFill",
                    "type": CtTextUnderlineFillGroupWrapper,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    latin: CtTextFont | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ea: CtTextFont | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    cs: CtTextFont | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    sym: CtTextFont | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    hlink_click: CtHyperlink1 | None = field(
        default=None,
        metadata={
            "name": "hlinkClick",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    hlink_mouse_over: CtHyperlink1 | None = field(
        default=None,
        metadata={
            "name": "hlinkMouseOver",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    rtl: CtBoolean1 | None = field(
        default=None,
        metadata={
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
    kumimoji: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    alt_lang: str | None = field(
        default=None,
        metadata={
            "name": "altLang",
            "type": "Attribute",
        },
    )
    sz: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 100,
            "max_inclusive": 400000,
        },
    )
    b: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    i: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    u: StTextUnderlineType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    strike: StTextStrikeType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    kern: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 400000,
        },
    )
    cap: StTextCapsType = field(
        default=StTextCapsType.NONE,
        metadata={
            "type": "Attribute",
        },
    )
    spc: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    normalize_h: bool | None = field(
        default=None,
        metadata={
            "name": "normalizeH",
            "type": "Attribute",
        },
    )
    baseline: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    no_proof: bool | None = field(
        default=None,
        metadata={
            "name": "noProof",
            "type": "Attribute",
        },
    )
    dirty: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    err: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    smt_clean: bool = field(
        default=True,
        metadata={
            "name": "smtClean",
            "type": "Attribute",
        },
    )
    smt_id: int = field(
        default=0,
        metadata={
            "name": "smtId",
            "type": "Attribute",
        },
    )
    bmk: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
