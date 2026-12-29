from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtOleItem:
    class Meta:
        name = "CT_OleItem"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    icon: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    advise: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    prefer_pic: bool = field(
        default=False,
        metadata={
            "name": "preferPic",
            "type": "Attribute",
        },
    )
