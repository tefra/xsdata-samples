from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.note_size_type import NoteSizeType


@dataclass(kw_only=True)
class NoteSize:
    class Meta:
        name = "note-size"

    type_value: NoteSizeType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    value: str = field()
