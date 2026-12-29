from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_notes_master import CtNotesMaster

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class NotesMaster(CtNotesMaster):
    class Meta:
        name = "notesMaster"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
