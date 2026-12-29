from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_web_publish_item import CtWebPublishItem

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWebPublishItems:
    class Meta:
        name = "CT_WebPublishItems"

    web_publish_item: list[CtWebPublishItem] = field(
        default_factory=list,
        metadata={
            "name": "webPublishItem",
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
