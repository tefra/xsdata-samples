from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tlole_chart_build_type import StTloleChartBuildType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTloleBuildChart:
    class Meta:
        name = "CT_TLOleBuildChart"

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
    bld: StTloleChartBuildType = field(
        default=StTloleChartBuildType.ALL_AT_ONCE,
        metadata={
            "type": "Attribute",
        },
    )
    anim_bg: bool = field(
        default=True,
        metadata={
            "name": "animBg",
            "type": "Attribute",
        },
    )
