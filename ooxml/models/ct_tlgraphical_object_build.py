from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_animation_graphical_object_build_properties import (
    CtAnimationGraphicalObjectBuildProperties,
)
from ooxml.models.ct_empty_2 import CtEmpty2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlgraphicalObjectBuild:
    class Meta:
        name = "CT_TLGraphicalObjectBuild"

    bld_as_one_or_bld_sub: (
        CtEmpty2 | CtAnimationGraphicalObjectBuildProperties
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bldAsOne",
                    "type": CtEmpty2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "bldSub",
                    "type": CtAnimationGraphicalObjectBuildProperties,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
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
