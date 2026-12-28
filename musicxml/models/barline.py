from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.bar_style import BarStyle
from musicxml.models.barline_location import BarlineLocation
from musicxml.models.coda import Coda
from musicxml.models.ending import Ending
from musicxml.models.fermata import Fermata
from musicxml.models.footnote import Footnote
from musicxml.models.level import Level
from musicxml.models.repeat import Repeat
from musicxml.models.segno import Segno
from musicxml.models.wavy_line import WavyLine


@dataclass(kw_only=True)
class Barline:
    class Meta:
        name = "barline"

    location: BarlineLocation = field(
        default=BarlineLocation.RIGHT,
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
    divisions: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    coda_attribute: str | None = field(
        default=None,
        metadata={
            "name": "coda",
            "type": "Attribute",
        },
    )
    segno_attribute: str | None = field(
        default=None,
        metadata={
            "name": "segno",
            "type": "Attribute",
        },
    )
    bar_style: BarStyle | None = field(
        default=None,
        metadata={
            "name": "bar-style",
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
    wavy_line: WavyLine | None = field(
        default=None,
        metadata={
            "name": "wavy-line",
            "type": "Element",
        },
    )
    segno: Segno | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    coda: Coda | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    fermata: list[Fermata] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 2,
        },
    )
    ending: Ending | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    repeat: Repeat | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
