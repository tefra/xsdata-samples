from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.mordent_accelerate import MordentAccelerate
from musicxml.models.mordent_approach import MordentApproach
from musicxml.models.mordent_departure import MordentDeparture
from musicxml.models.mordent_long import MordentLong
from musicxml.models.mordent_placement import MordentPlacement
from musicxml.models.mordent_start_note import MordentStartNote
from musicxml.models.mordent_trill_step import MordentTrillStep
from musicxml.models.mordent_two_note_turn import MordentTwoNoteTurn


@dataclass(kw_only=True)
class Mordent:
    class Meta:
        name = "mordent"

    long: MordentLong | None = field(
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
    accelerate: MordentAccelerate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    two_note_turn: MordentTwoNoteTurn | None = field(
        default=None,
        metadata={
            "name": "two-note-turn",
            "type": "Attribute",
        },
    )
    trill_step: MordentTrillStep | None = field(
        default=None,
        metadata={
            "name": "trill-step",
            "type": "Attribute",
        },
    )
    start_note: MordentStartNote | None = field(
        default=None,
        metadata={
            "name": "start-note",
            "type": "Attribute",
        },
    )
    placement: MordentPlacement | None = field(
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
    departure: MordentDeparture | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    approach: MordentApproach | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
