from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.metronome_beam import MetronomeBeam
from musicxml.models.metronome_dot import MetronomeDot
from musicxml.models.metronome_tied import MetronomeTied
from musicxml.models.metronome_tuplet import MetronomeTuplet
from musicxml.models.metronome_type import MetronomeType


@dataclass(kw_only=True)
class MetronomeNote:
    class Meta:
        name = "metronome-note"

    metronome_type: MetronomeType = field(
        metadata={
            "name": "metronome-type",
            "type": "Element",
        }
    )
    metronome_dot: list[MetronomeDot] = field(
        default_factory=list,
        metadata={
            "name": "metronome-dot",
            "type": "Element",
        },
    )
    metronome_beam: list[MetronomeBeam] = field(
        default_factory=list,
        metadata={
            "name": "metronome-beam",
            "type": "Element",
        },
    )
    metronome_tied: MetronomeTied | None = field(
        default=None,
        metadata={
            "name": "metronome-tied",
            "type": "Element",
        },
    )
    metronome_tuplet: MetronomeTuplet | None = field(
        default=None,
        metadata={
            "name": "metronome-tuplet",
            "type": "Element",
        },
    )
