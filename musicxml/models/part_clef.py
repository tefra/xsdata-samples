from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.clef_octave_change import ClefOctaveChange
from musicxml.models.line import Line
from musicxml.models.sign import Sign


@dataclass(kw_only=True)
class PartClef:
    class Meta:
        name = "part-clef"

    sign: Sign = field(
        metadata={
            "type": "Element",
        }
    )
    line: Line | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    clef_octave_change: ClefOctaveChange | None = field(
        default=None,
        metadata={
            "name": "clef-octave-change",
            "type": "Element",
        },
    )
