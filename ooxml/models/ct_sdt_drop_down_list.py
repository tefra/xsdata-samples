from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_sdt_list_item import CtSdtListItem

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSdtDropDownList:
    class Meta:
        name = "CT_SdtDropDownList"

    list_item: list[CtSdtListItem] = field(
        default_factory=list,
        metadata={
            "name": "listItem",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    last_value: str | None = field(
        default=None,
        metadata={
            "name": "lastValue",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
