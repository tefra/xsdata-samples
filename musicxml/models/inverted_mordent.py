from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.inverted_mordent_accelerate import (
    InvertedMordentAccelerate,
)
from musicxml.models.inverted_mordent_approach import InvertedMordentApproach
from musicxml.models.inverted_mordent_departure import InvertedMordentDeparture
from musicxml.models.inverted_mordent_long import InvertedMordentLong
from musicxml.models.inverted_mordent_placement import InvertedMordentPlacement
from musicxml.models.inverted_mordent_start_note import (
    InvertedMordentStartNote,
)
from musicxml.models.inverted_mordent_trill_step import (
    InvertedMordentTrillStep,
)
from musicxml.models.inverted_mordent_two_note_turn import (
    InvertedMordentTwoNoteTurn,
)


@dataclass(kw_only=True)
class InvertedMordent:
    class Meta:
        name = "inverted-mordent"

    long: InvertedMordentLong | None = field(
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
    accelerate: InvertedMordentAccelerate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    two_note_turn: InvertedMordentTwoNoteTurn | None = field(
        default=None,
        metadata={
            "name": "two-note-turn",
            "type": "Attribute",
        },
    )
    trill_step: InvertedMordentTrillStep | None = field(
        default=None,
        metadata={
            "name": "trill-step",
            "type": "Attribute",
        },
    )
    start_note: InvertedMordentStartNote | None = field(
        default=None,
        metadata={
            "name": "start-note",
            "type": "Attribute",
        },
    )
    placement: InvertedMordentPlacement | None = field(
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
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    departure: InvertedMordentDeparture | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    approach: InvertedMordentApproach | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
