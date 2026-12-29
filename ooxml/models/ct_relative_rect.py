from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtRelativeRect:
    class Meta:
        name = "CT_RelativeRect"

    l: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
    t: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
    r: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
    b: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
