from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_jc import CtJc
from ooxml.models.ct_level_suffix import CtLevelSuffix
from ooxml.models.ct_level_text import CtLevelText
from ooxml.models.ct_lvl_legacy import CtLvlLegacy
from ooxml.models.ct_num_fmt_2 import CtNumFmt2
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_ppr_general import CtPprGeneral
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtLvl2:
    class Meta:
        name = "CT_Lvl"

    start: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_fmt: CtNumFmt2 | None = field(
        default=None,
        metadata={
            "name": "numFmt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lvl_restart: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "lvlRestart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    p_style: CtString2 | None = field(
        default=None,
        metadata={
            "name": "pStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    is_lgl: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "isLgl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suff: CtLevelSuffix | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lvl_text: CtLevelText | None = field(
        default=None,
        metadata={
            "name": "lvlText",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lvl_pic_bullet_id: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "lvlPicBulletId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    legacy: CtLvlLegacy | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lvl_jc: CtJc | None = field(
        default=None,
        metadata={
            "name": "lvlJc",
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
    ilvl: int = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    tplc: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )
    tentative: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
