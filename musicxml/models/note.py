from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental import Accidental
from musicxml.models.beam import Beam
from musicxml.models.chord import Chord
from musicxml.models.cue import Cue
from musicxml.models.dot import Dot
from musicxml.models.duration import Duration
from musicxml.models.footnote import Footnote
from musicxml.models.grace import Grace
from musicxml.models.instrument import Instrument
from musicxml.models.level import Level
from musicxml.models.listen import Listen
from musicxml.models.lyric import Lyric
from musicxml.models.notations import Notations
from musicxml.models.note_pizzicato import NotePizzicato
from musicxml.models.note_print_dot import NotePrintDot
from musicxml.models.note_print_leger import NotePrintLeger
from musicxml.models.note_print_lyric import NotePrintLyric
from musicxml.models.note_print_object import NotePrintObject
from musicxml.models.note_print_spacing import NotePrintSpacing
from musicxml.models.notehead import Notehead
from musicxml.models.notehead_text import NoteheadText
from musicxml.models.pitch import Pitch
from musicxml.models.play import Play
from musicxml.models.rest import Rest
from musicxml.models.staff import Staff
from musicxml.models.stem import Stem
from musicxml.models.tie import Tie
from musicxml.models.time_modification import TimeModification
from musicxml.models.type_mod import Type
from musicxml.models.unpitched import Unpitched
from musicxml.models.voice import Voice


@dataclass(kw_only=True)
class Note:
    class Meta:
        name = "note"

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
    pizzicato: NotePizzicato | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    time_only: str | None = field(
        default=None,
        metadata={
            "name": "time-only",
            "type": "Attribute",
        },
    )
    release: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    attack: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    end_dynamics: str | None = field(
        default=None,
        metadata={
            "name": "end-dynamics",
            "type": "Attribute",
        },
    )
    dynamics: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    print_leger: NotePrintLeger | None = field(
        default=None,
        metadata={
            "name": "print-leger",
            "type": "Attribute",
        },
    )
    print_lyric: NotePrintLyric | None = field(
        default=None,
        metadata={
            "name": "print-lyric",
            "type": "Attribute",
        },
    )
    print_spacing: NotePrintSpacing | None = field(
        default=None,
        metadata={
            "name": "print-spacing",
            "type": "Attribute",
        },
    )
    print_dot: NotePrintDot | None = field(
        default=None,
        metadata={
            "name": "print-dot",
            "type": "Attribute",
        },
    )
    print_object: NotePrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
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
        Grace | Chord | Pitch | Unpitched | Rest | Tie | Cue | Duration
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "grace",
                    "type": Grace,
                },
                {
                    "name": "chord",
                    "type": Chord,
                },
                {
                    "name": "pitch",
                    "type": Pitch,
                },
                {
                    "name": "unpitched",
                    "type": Unpitched,
                },
                {
                    "name": "rest",
                    "type": Rest,
                },
                {
                    "name": "tie",
                    "type": Tie,
                    "max_occurs": 2,
                },
                {
                    "name": "cue",
                    "type": Cue,
                },
                {
                    "name": "duration",
                    "type": Duration,
                },
            ),
            "min_occurs": 2,
            "max_occurs": 5,
        },
    )
    instrument: list[Instrument] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    footnote: Footnote | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    level: Level | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    voice: Voice | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    type_value: Type | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
        },
    )
    dot: list[Dot] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    accidental: Accidental | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    time_modification: TimeModification | None = field(
        default=None,
        metadata={
            "name": "time-modification",
            "type": "Element",
        },
    )
    stem: Stem | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    notehead: Notehead | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    notehead_text: NoteheadText | None = field(
        default=None,
        metadata={
            "name": "notehead-text",
            "type": "Element",
        },
    )
    staff: Staff | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    beam: list[Beam] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    notations: list[Notations] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    lyric: list[Lyric] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    play: Play | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    listen: Listen | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
