from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_item import CtItem

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtItems:
    class Meta:
        name = "CT_Items"

    item: list[CtItem] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
