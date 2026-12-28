from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.first_fret import FirstFret
from musicxml.models.frame_frets import FrameFrets
from musicxml.models.frame_halign import FrameHalign
from musicxml.models.frame_note import FrameNote
from musicxml.models.frame_strings import FrameStrings
from musicxml.models.frame_valign import FrameValign


@dataclass(kw_only=True)
class Frame:
    class Meta:
        name = "frame"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    unplayed: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    width: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    height: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: FrameValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: FrameHalign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    frame_strings: FrameStrings = field(
        metadata={
            "name": "frame-strings",
            "type": "Element",
        }
    )
    frame_frets: FrameFrets = field(
        metadata={
            "name": "frame-frets",
            "type": "Element",
        }
    )
    first_fret: FirstFret | None = field(
        default=None,
        metadata={
            "name": "first-fret",
            "type": "Element",
        },
    )
    frame_note: list[FrameNote] = field(
        default_factory=list,
        metadata={
            "name": "frame-note",
            "type": "Element",
            "min_occurs": 1,
        },
    )
