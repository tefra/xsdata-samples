from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_x import CtX
from ooxml.models.st_item_type import StItemType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtI:
    class Meta:
        name = "CT_I"

    x: list[CtX] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    t: StItemType = field(
        default=StItemType.DATA,
        metadata={
            "type": "Attribute",
        },
    )
    r: int = field(
        default=0,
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
