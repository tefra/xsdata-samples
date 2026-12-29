from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dde_values import CtDdeValues

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDdeItem:
    class Meta:
        name = "CT_DdeItem"

    values: CtDdeValues | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    name: str = field(
        default="0",
        metadata={
            "type": "Attribute",
        },
    )
    ole: bool = field(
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
