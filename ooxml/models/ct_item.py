from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_item_type import StItemType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtItem:
    class Meta:
        name = "CT_Item"

    n: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    t: StItemType = field(
        default=StItemType.DATA,
        metadata={
            "type": "Attribute",
        },
    )
    h: bool = field(
        default=False,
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
    sd: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    f: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    m: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    c: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    x: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    d: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    e: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
