from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.display_octave import DisplayOctave
from musicxml.models.display_step import DisplayStep


@dataclass(kw_only=True)
class Unpitched:
    class Meta:
        name = "unpitched"

    display_step: DisplayStep | None = field(
        default=None,
        metadata={
            "name": "display-step",
            "type": "Element",
        },
    )
    display_octave: DisplayOctave | None = field(
        default=None,
        metadata={
            "name": "display-octave",
            "type": "Element",
        },
    )
