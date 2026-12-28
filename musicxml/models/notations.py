from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental_mark import AccidentalMark
from musicxml.models.arpeggiate import Arpeggiate
from musicxml.models.articulations import Articulations
from musicxml.models.dynamics import Dynamics
from musicxml.models.fermata import Fermata
from musicxml.models.footnote import Footnote
from musicxml.models.glissando import Glissando
from musicxml.models.level import Level
from musicxml.models.non_arpeggiate import NonArpeggiate
from musicxml.models.notations_print_object import NotationsPrintObject
from musicxml.models.ornaments import Ornaments
from musicxml.models.other_notation import OtherNotation
from musicxml.models.slide import Slide
from musicxml.models.slur import Slur
from musicxml.models.technical import Technical
from musicxml.models.tied import Tied
from musicxml.models.tuplet import Tuplet


@dataclass(kw_only=True)
class Notations:
    class Meta:
        name = "notations"

    print_object: NotationsPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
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
    choice: list[
        Tied
        | Slur
        | Tuplet
        | Glissando
        | Slide
        | Ornaments
        | Technical
        | Articulations
        | Dynamics
        | Fermata
        | Arpeggiate
        | NonArpeggiate
        | AccidentalMark
        | OtherNotation
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tied",
                    "type": Tied,
                },
                {
                    "name": "slur",
                    "type": Slur,
                },
                {
                    "name": "tuplet",
                    "type": Tuplet,
                },
                {
                    "name": "glissando",
                    "type": Glissando,
                },
                {
                    "name": "slide",
                    "type": Slide,
                },
                {
                    "name": "ornaments",
                    "type": Ornaments,
                },
                {
                    "name": "technical",
                    "type": Technical,
                },
                {
                    "name": "articulations",
                    "type": Articulations,
                },
                {
                    "name": "dynamics",
                    "type": Dynamics,
                },
                {
                    "name": "fermata",
                    "type": Fermata,
                },
                {
                    "name": "arpeggiate",
                    "type": Arpeggiate,
                },
                {
                    "name": "non-arpeggiate",
                    "type": NonArpeggiate,
                },
                {
                    "name": "accidental-mark",
                    "type": AccidentalMark,
                },
                {
                    "name": "other-notation",
                    "type": OtherNotation,
                },
            ),
        },
    )
