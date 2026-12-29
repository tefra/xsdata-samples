from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_long_hex_number import CtLongHexNumber
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_ppr_general import CtPprGeneral
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_tbl_pr_base import CtTblPrBase
from ooxml.models.ct_tbl_style_pr import CtTblStylePr
from ooxml.models.ct_tc_pr import CtTcPr
from ooxml.models.ct_tr_pr import CtTrPr
from ooxml.models.st_on_off1 import StOnOff1
from ooxml.models.st_style_type import StStyleType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtStyle3:
    class Meta:
        name = "CT_Style"

    name: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    aliases: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    based_on: CtString2 | None = field(
        default=None,
        metadata={
            "name": "basedOn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    next: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    link: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    auto_redefine: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "autoRedefine",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hidden: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ui_priority: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "uiPriority",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    semi_hidden: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "semiHidden",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    unhide_when_used: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "unhideWhenUsed",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    q_format: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "qFormat",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    locked: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    personal: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    personal_compose: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "personalCompose",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    personal_reply: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "personalReply",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    rsid: CtLongHexNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    p_pr: CtPprGeneral | None = field(
        default=None,
        metadata={
            "name": "pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    r_pr: CtRpr2 | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_pr: CtTblPrBase | None = field(
        default=None,
        metadata={
            "name": "tblPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tr_pr: CtTrPr | None = field(
        default=None,
        metadata={
            "name": "trPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tc_pr: CtTcPr | None = field(
        default=None,
        metadata={
            "name": "tcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tbl_style_pr: list[CtTblStylePr] = field(
        default_factory=list,
        metadata={
            "name": "tblStylePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    type_value: StStyleType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    style_id: str | None = field(
        default=None,
        metadata={
            "name": "styleId",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    default: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    custom_style: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "customStyle",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
