from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dde_item import CtDdeItem

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDdeItems:
    class Meta:
        name = "CT_DdeItems"

    dde_item: list[CtDdeItem] = field(
        default_factory=list,
        metadata={
            "name": "ddeItem",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
