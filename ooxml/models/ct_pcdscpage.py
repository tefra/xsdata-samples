from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_page_item import CtPageItem

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPcdscpage:
    class Meta:
        name = "CT_PCDSCPage"

    page_item: list[CtPageItem] = field(
        default_factory=list,
        metadata={
            "name": "pageItem",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
