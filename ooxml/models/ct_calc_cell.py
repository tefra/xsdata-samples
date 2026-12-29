from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCalcCell:
    class Meta:
        name = "CT_CalcCell"

    r: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    i: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    s: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    l: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    t: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    a: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
