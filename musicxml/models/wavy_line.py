from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.wavy_line_accelerate import WavyLineAccelerate
from musicxml.models.wavy_line_number import WavyLineNumber
from musicxml.models.wavy_line_placement import WavyLinePlacement
from musicxml.models.wavy_line_start_note import WavyLineStartNote
from musicxml.models.wavy_line_trill_step import WavyLineTrillStep
from musicxml.models.wavy_line_two_note_turn import WavyLineTwoNoteTurn
from musicxml.models.wavy_line_type import WavyLineType


@dataclass(kw_only=True)
class WavyLine:
    class Meta:
        name = "wavy-line"

    type_value: WavyLineType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    last_beat: str | None = field(
        default=None,
        metadata={
            "name": "last-beat",
            "type": "Attribute",
        },
    )
    second_beat: str | None = field(
        default=None,
        metadata={
            "name": "second-beat",
            "type": "Attribute",
        },
    )
    beats: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    accelerate: WavyLineAccelerate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    two_note_turn: WavyLineTwoNoteTurn | None = field(
        default=None,
        metadata={
            "name": "two-note-turn",
            "type": "Attribute",
        },
    )
    trill_step: WavyLineTrillStep | None = field(
        default=None,
        metadata={
            "name": "trill-step",
            "type": "Attribute",
        },
    )
    start_note: WavyLineStartNote | None = field(
        default=None,
        metadata={
            "name": "start-note",
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: WavyLinePlacement | None = field(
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
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    number: WavyLineNumber | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
