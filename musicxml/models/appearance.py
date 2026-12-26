from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.distance import Distance
from musicxml.models.glyph import Glyph
from musicxml.models.line_width import LineWidth
from musicxml.models.note_size import NoteSize
from musicxml.models.other_appearance import OtherAppearance


@dataclass(kw_only=True)
class Appearance:
    class Meta:
        name = "appearance"

    line_width: list[LineWidth] = field(
        default_factory=list,
        metadata={
            "name": "line-width",
            "type": "Element",
        },
    )
    note_size: list[NoteSize] = field(
        default_factory=list,
        metadata={
            "name": "note-size",
            "type": "Element",
        },
    )
    distance: list[Distance] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    glyph: list[Glyph] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    other_appearance: list[OtherAppearance] = field(
        default_factory=list,
        metadata={
            "name": "other-appearance",
            "type": "Element",
        },
    )
