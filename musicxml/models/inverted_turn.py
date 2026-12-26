from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.inverted_turn_accelerate import InvertedTurnAccelerate
from musicxml.models.inverted_turn_placement import InvertedTurnPlacement
from musicxml.models.inverted_turn_slash import InvertedTurnSlash
from musicxml.models.inverted_turn_start_note import InvertedTurnStartNote
from musicxml.models.inverted_turn_trill_step import InvertedTurnTrillStep
from musicxml.models.inverted_turn_two_note_turn import InvertedTurnTwoNoteTurn


@dataclass(kw_only=True)
class InvertedTurn:
    class Meta:
        name = "inverted-turn"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    slash: InvertedTurnSlash | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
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
    accelerate: InvertedTurnAccelerate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    two_note_turn: InvertedTurnTwoNoteTurn | None = field(
        default=None,
        metadata={
            "name": "two-note-turn",
            "type": "Attribute",
        },
    )
    trill_step: InvertedTurnTrillStep | None = field(
        default=None,
        metadata={
            "name": "trill-step",
            "type": "Attribute",
        },
    )
    start_note: InvertedTurnStartNote | None = field(
        default=None,
        metadata={
            "name": "start-note",
            "type": "Attribute",
        },
    )
    placement: InvertedTurnPlacement | None = field(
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
    font_weight: str | None = field(
        default=None,
        metadata={
            "name": "font-weight",
            "type": "Attribute",
        },
    )
    font_size: str | None = field(
        default=None,
        metadata={
            "name": "font-size",
            "type": "Attribute",
        },
    )
    font_style: str | None = field(
        default=None,
        metadata={
            "name": "font-style",
            "type": "Attribute",
        },
    )
    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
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
