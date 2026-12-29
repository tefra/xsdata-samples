from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_slide_id_list_entry import CtSlideIdListEntry

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideIdList:
    class Meta:
        name = "CT_SlideIdList"

    sld_id: list[CtSlideIdListEntry] = field(
        default_factory=list,
        metadata={
            "name": "sldId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
