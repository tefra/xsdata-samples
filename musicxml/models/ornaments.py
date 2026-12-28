from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental_mark import AccidentalMark
from musicxml.models.delayed_inverted_turn import DelayedInvertedTurn
from musicxml.models.delayed_turn import DelayedTurn
from musicxml.models.haydn import Haydn
from musicxml.models.inverted_mordent import InvertedMordent
from musicxml.models.inverted_turn import InvertedTurn
from musicxml.models.inverted_vertical_turn import InvertedVerticalTurn
from musicxml.models.mordent import Mordent
from musicxml.models.other_ornament import OtherOrnament
from musicxml.models.schleifer import Schleifer
from musicxml.models.shake import Shake
from musicxml.models.tremolo import Tremolo
from musicxml.models.trill_mark import TrillMark
from musicxml.models.turn import Turn
from musicxml.models.vertical_turn import VerticalTurn
from musicxml.models.wavy_line import WavyLine


@dataclass(kw_only=True)
class Ornaments:
    class Meta:
        name = "ornaments"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    choice: list[
        TrillMark
        | Turn
        | DelayedTurn
        | InvertedTurn
        | DelayedInvertedTurn
        | VerticalTurn
        | InvertedVerticalTurn
        | Shake
        | WavyLine
        | Mordent
        | InvertedMordent
        | Schleifer
        | Tremolo
        | Haydn
        | OtherOrnament
        | AccidentalMark
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "trill-mark",
                    "type": TrillMark,
                },
                {
                    "name": "turn",
                    "type": Turn,
                },
                {
                    "name": "delayed-turn",
                    "type": DelayedTurn,
                },
                {
                    "name": "inverted-turn",
                    "type": InvertedTurn,
                },
                {
                    "name": "delayed-inverted-turn",
                    "type": DelayedInvertedTurn,
                },
                {
                    "name": "vertical-turn",
                    "type": VerticalTurn,
                },
                {
                    "name": "inverted-vertical-turn",
                    "type": InvertedVerticalTurn,
                },
                {
                    "name": "shake",
                    "type": Shake,
                },
                {
                    "name": "wavy-line",
                    "type": WavyLine,
                },
                {
                    "name": "mordent",
                    "type": Mordent,
                },
                {
                    "name": "inverted-mordent",
                    "type": InvertedMordent,
                },
                {
                    "name": "schleifer",
                    "type": Schleifer,
                },
                {
                    "name": "tremolo",
                    "type": Tremolo,
                },
                {
                    "name": "haydn",
                    "type": Haydn,
                },
                {
                    "name": "other-ornament",
                    "type": OtherOrnament,
                },
                {
                    "name": "accidental-mark",
                    "type": AccidentalMark,
                },
            ),
        },
    )
