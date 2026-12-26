from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.extend import Extend
from musicxml.models.figure_number import FigureNumber
from musicxml.models.footnote import Footnote
from musicxml.models.level import Level
from musicxml.models.prefix import Prefix
from musicxml.models.suffix import Suffix


@dataclass(kw_only=True)
class Figure:
    class Meta:
        name = "figure"

    prefix: Prefix | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    figure_number: FigureNumber | None = field(
        default=None,
        metadata={
            "name": "figure-number",
            "type": "Element",
        },
    )
    suffix: Suffix | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    extend: Extend | None = field(
        default=None,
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
