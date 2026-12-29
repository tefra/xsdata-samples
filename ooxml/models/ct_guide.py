from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_direction_3 import StDirection3

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtGuide:
    class Meta:
        name = "CT_Guide"

    orient: StDirection3 = field(
        default=StDirection3.VERT,
        metadata={
            "type": "Attribute",
        },
    )
    pos: int | str = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
