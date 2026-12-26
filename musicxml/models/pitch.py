from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.alter import Alter
from musicxml.models.octave import Octave
from musicxml.models.step import Step


@dataclass(kw_only=True)
class Pitch:
    class Meta:
        name = "pitch"

    step: Step = field(
        metadata={
            "type": "Element",
        }
    )
    alter: Alter | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    octave: Octave = field(
        metadata={
            "type": "Element",
        }
    )
