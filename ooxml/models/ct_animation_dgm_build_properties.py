from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_animation_dgm_build_type import StAnimationDgmBuildType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAnimationDgmBuildProperties:
    class Meta:
        name = "CT_AnimationDgmBuildProperties"

    bld: StAnimationDgmBuildType = field(
        default=StAnimationDgmBuildType.ALL_AT_ONCE,
        metadata={
            "type": "Attribute",
        },
    )
    rev: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
