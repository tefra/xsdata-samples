from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_slide_layout_id_list_entry import CtSlideLayoutIdListEntry

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideLayoutIdList:
    class Meta:
        name = "CT_SlideLayoutIdList"

    sld_layout_id: list[CtSlideLayoutIdListEntry] = field(
        default_factory=list,
        metadata={
            "name": "sldLayoutId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
