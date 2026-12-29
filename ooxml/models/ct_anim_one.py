from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_anim_one_str import StAnimOneStr

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtAnimOne:
    class Meta:
        name = "CT_AnimOne"

    val: StAnimOneStr = field(
        default=StAnimOneStr.ONE,
        metadata={
            "type": "Attribute",
        },
    )
