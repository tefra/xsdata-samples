from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_slide_master_id_list_entry import CtSlideMasterIdListEntry

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideMasterIdList:
    class Meta:
        name = "CT_SlideMasterIdList"

    sld_master_id: list[CtSlideMasterIdListEntry] = field(
        default_factory=list,
        metadata={
            "name": "sldMasterId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
