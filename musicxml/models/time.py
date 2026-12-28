from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beat_type import BeatType
from musicxml.models.beats import Beats
from musicxml.models.interchangeable import Interchangeable
from musicxml.models.senza_misura import SenzaMisura
from musicxml.models.time_halign import TimeHalign
from musicxml.models.time_print_object import TimePrintObject
from musicxml.models.time_separator import TimeSeparator
from musicxml.models.time_symbol import TimeSymbol
from musicxml.models.time_valign import TimeValign


@dataclass(kw_only=True)
class Time:
    class Meta:
        name = "time"

    number: str | None = field(
        default=None,
        metadata={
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
    print_object: TimePrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    valign: TimeValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: TimeHalign | None = field(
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
    separator: TimeSeparator | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    symbol: TimeSymbol | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    choice: list[Beats | BeatType | Interchangeable | SenzaMisura] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "beats",
                    "type": Beats,
                },
                {
                    "name": "beat-type",
                    "type": BeatType,
                },
                {
                    "name": "interchangeable",
                    "type": Interchangeable,
                },
                {
                    "name": "senza-misura",
                    "type": SenzaMisura,
                },
            ),
            "min_occurs": 1,
        },
    )
