from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_handout_master_id_list_entry import (
    CtHandoutMasterIdListEntry,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtHandoutMasterIdList:
    class Meta:
        name = "CT_HandoutMasterIdList"

    handout_master_id: CtHandoutMasterIdListEntry | None = field(
        default=None,
        metadata={
            "name": "handoutMasterId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
