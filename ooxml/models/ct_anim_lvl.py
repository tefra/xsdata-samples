from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_anim_lvl_str import StAnimLvlStr

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtAnimLvl:
    class Meta:
        name = "CT_AnimLvl"

    val: StAnimLvlStr = field(
        default=StAnimLvlStr.NONE,
        metadata={
            "type": "Attribute",
        },
    )
