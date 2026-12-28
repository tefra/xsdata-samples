from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beat_unit import BeatUnit
from musicxml.models.beat_unit_dot import BeatUnitDot
from musicxml.models.beat_unit_tied import BeatUnitTied
from musicxml.models.metronome_arrows import MetronomeArrows
from musicxml.models.metronome_halign import MetronomeHalign
from musicxml.models.metronome_justify import MetronomeJustify
from musicxml.models.metronome_note import MetronomeNote
from musicxml.models.metronome_parentheses import MetronomeParentheses
from musicxml.models.metronome_print_object import MetronomePrintObject
from musicxml.models.metronome_relation import MetronomeRelation
from musicxml.models.metronome_valign import MetronomeValign
from musicxml.models.per_minute import PerMinute


@dataclass(kw_only=True)
class Metronome:
    class Meta:
        name = "metronome"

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
    parentheses: MetronomeParentheses | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    justify: MetronomeJustify | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    print_object: MetronomePrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    valign: MetronomeValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: MetronomeHalign | None = field(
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
    choice: list[
        BeatUnit
        | BeatUnitDot
        | BeatUnitTied
        | PerMinute
        | MetronomeArrows
        | MetronomeNote
        | MetronomeRelation
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "beat-unit",
                    "type": BeatUnit,
                    "max_occurs": 2,
                },
                {
                    "name": "beat-unit-dot",
                    "type": BeatUnitDot,
                },
                {
                    "name": "beat-unit-tied",
                    "type": BeatUnitTied,
                },
                {
                    "name": "per-minute",
                    "type": PerMinute,
                },
                {
                    "name": "metronome-arrows",
                    "type": MetronomeArrows,
                },
                {
                    "name": "metronome-note",
                    "type": MetronomeNote,
                },
                {
                    "name": "metronome-relation",
                    "type": MetronomeRelation,
                },
            ),
            "min_occurs": 1,
        },
    )
