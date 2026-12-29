from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tltemplate_list import CtTltemplateList
from ooxml.models.st_tlpara_build_type import StTlparaBuildType
from ooxml.models.st_tltime_indefinite import StTltimeIndefinite

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlbuildParagraph:
    class Meta:
        name = "CT_TLBuildParagraph"

    tmpl_lst: CtTltemplateList | None = field(
        default=None,
        metadata={
            "name": "tmplLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    spid: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    grp_id: int = field(
        metadata={
            "name": "grpId",
            "type": "Attribute",
        }
    )
    ui_expand: bool = field(
        default=False,
        metadata={
            "name": "uiExpand",
            "type": "Attribute",
        },
    )
    build: StTlparaBuildType = field(
        default=StTlparaBuildType.WHOLE,
        metadata={
            "type": "Attribute",
        },
    )
    bld_lvl: int = field(
        default=1,
        metadata={
            "name": "bldLvl",
            "type": "Attribute",
        },
    )
    anim_bg: bool = field(
        default=False,
        metadata={
            "name": "animBg",
            "type": "Attribute",
        },
    )
    auto_update_anim_bg: bool = field(
        default=True,
        metadata={
            "name": "autoUpdateAnimBg",
            "type": "Attribute",
        },
    )
    rev: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    adv_auto: int | StTltimeIndefinite = field(
        default=StTltimeIndefinite.INDEFINITE,
        metadata={
            "name": "advAuto",
            "type": "Attribute",
        },
    )
