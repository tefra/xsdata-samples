from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ole_item import CtOleItem

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtOleItems:
    class Meta:
        name = "CT_OleItems"

    ole_item: list[CtOleItem] = field(
        default_factory=list,
        metadata={
            "name": "oleItem",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
