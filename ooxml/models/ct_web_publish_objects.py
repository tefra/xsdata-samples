from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_web_publish_object import CtWebPublishObject

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWebPublishObjects:
    class Meta:
        name = "CT_WebPublishObjects"

    web_publish_object: list[CtWebPublishObject] = field(
        default_factory=list,
        metadata={
            "name": "webPublishObject",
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
