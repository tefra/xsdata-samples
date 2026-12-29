from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtBreak:
    class Meta:
        name = "CT_Break"

    id: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    min: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    max: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    man: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    pt: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
