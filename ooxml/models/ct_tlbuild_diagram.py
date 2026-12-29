from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tldiagram_build_type import StTldiagramBuildType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlbuildDiagram:
    class Meta:
        name = "CT_TLBuildDiagram"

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
    bld: StTldiagramBuildType = field(
        default=StTldiagramBuildType.WHOLE,
        metadata={
            "type": "Attribute",
        },
    )
