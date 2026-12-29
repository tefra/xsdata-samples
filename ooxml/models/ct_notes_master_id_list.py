from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_notes_master_id_list_entry import CtNotesMasterIdListEntry

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtNotesMasterIdList:
    class Meta:
        name = "CT_NotesMasterIdList"

    notes_master_id: CtNotesMasterIdListEntry | None = field(
        default=None,
        metadata={
            "name": "notesMasterId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
