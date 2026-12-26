from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.pedal_alter import PedalAlter
from musicxml.models.pedal_step import PedalStep


@dataclass(kw_only=True)
class PedalTuning:
    class Meta:
        name = "pedal-tuning"

    pedal_step: PedalStep = field(
        metadata={
            "name": "pedal-step",
            "type": "Element",
        }
    )
    pedal_alter: PedalAlter = field(
        metadata={
            "name": "pedal-alter",
            "type": "Element",
        }
    )
