from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.attributes import Attributes
from musicxml.models.backup import Backup
from musicxml.models.barline import Barline
from musicxml.models.bookmark import Bookmark
from musicxml.models.direction import Direction
from musicxml.models.figured_bass import FiguredBass
from musicxml.models.forward import Forward
from musicxml.models.grouping import Grouping
from musicxml.models.harmony import Harmony
from musicxml.models.link import Link
from musicxml.models.listening import Listening
from musicxml.models.measure_implicit import MeasureImplicit
from musicxml.models.measure_non_controlling import MeasureNonControlling
from musicxml.models.note import Note
from musicxml.models.print import Print
from musicxml.models.sound import Sound


@dataclass(kw_only=True)
class Measure:
    class Meta:
        name = "measure"

    number: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    width: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    non_controlling: MeasureNonControlling | None = field(
        default=None,
        metadata={
            "name": "non-controlling",
            "type": "Attribute",
        },
    )
    implicit: MeasureImplicit | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    text: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    choice: list[
        Note
        | Backup
        | Forward
        | Direction
        | Attributes
        | Harmony
        | FiguredBass
        | Print
        | Sound
        | Listening
        | Barline
        | Grouping
        | Link
        | Bookmark
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "note",
                    "type": Note,
                },
                {
                    "name": "backup",
                    "type": Backup,
                },
                {
                    "name": "forward",
                    "type": Forward,
                },
                {
                    "name": "direction",
                    "type": Direction,
                },
                {
                    "name": "attributes",
                    "type": Attributes,
                },
                {
                    "name": "harmony",
                    "type": Harmony,
                },
                {
                    "name": "figured-bass",
                    "type": FiguredBass,
                },
                {
                    "name": "print",
                    "type": Print,
                },
                {
                    "name": "sound",
                    "type": Sound,
                },
                {
                    "name": "listening",
                    "type": Listening,
                },
                {
                    "name": "barline",
                    "type": Barline,
                },
                {
                    "name": "grouping",
                    "type": Grouping,
                },
                {
                    "name": "link",
                    "type": Link,
                },
                {
                    "name": "bookmark",
                    "type": Bookmark,
                },
            ),
        },
    )
