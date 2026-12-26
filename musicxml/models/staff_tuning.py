from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.tuning_alter import TuningAlter
from musicxml.models.tuning_octave import TuningOctave
from musicxml.models.tuning_step import TuningStep


@dataclass(kw_only=True)
class StaffTuning:
    class Meta:
        name = "staff-tuning"

    line: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    tuning_step: TuningStep = field(
        metadata={
            "name": "tuning-step",
            "type": "Element",
        }
    )
    tuning_alter: TuningAlter | None = field(
        default=None,
        metadata={
            "name": "tuning-alter",
            "type": "Element",
        },
    )
    tuning_octave: TuningOctave = field(
        metadata={
            "name": "tuning-octave",
            "type": "Element",
        }
    )
