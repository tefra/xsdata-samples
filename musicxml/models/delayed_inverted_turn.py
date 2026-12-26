from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.delayed_inverted_turn_accelerate import (
    DelayedInvertedTurnAccelerate,
)
from musicxml.models.delayed_inverted_turn_placement import (
    DelayedInvertedTurnPlacement,
)
from musicxml.models.delayed_inverted_turn_slash import (
    DelayedInvertedTurnSlash,
)
from musicxml.models.delayed_inverted_turn_start_note import (
    DelayedInvertedTurnStartNote,
)
from musicxml.models.delayed_inverted_turn_trill_step import (
    DelayedInvertedTurnTrillStep,
)
from musicxml.models.delayed_inverted_turn_two_note_turn import (
    DelayedInvertedTurnTwoNoteTurn,
)


@dataclass(kw_only=True)
class DelayedInvertedTurn:
    class Meta:
        name = "delayed-inverted-turn"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    slash: DelayedInvertedTurnSlash | None = field(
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
    accelerate: DelayedInvertedTurnAccelerate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    two_note_turn: DelayedInvertedTurnTwoNoteTurn | None = field(
        default=None,
        metadata={
            "name": "two-note-turn",
            "type": "Attribute",
        },
    )
    trill_step: DelayedInvertedTurnTrillStep | None = field(
        default=None,
        metadata={
            "name": "trill-step",
            "type": "Attribute",
        },
    )
    start_note: DelayedInvertedTurnStartNote | None = field(
        default=None,
        metadata={
            "name": "start-note",
            "type": "Attribute",
        },
    )
    placement: DelayedInvertedTurnPlacement | None = field(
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
