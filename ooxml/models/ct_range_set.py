from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRangeSet:
    class Meta:
        name = "CT_RangeSet"

    i1: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    i2: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    i3: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    i4: int | None = field(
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
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sheet: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
