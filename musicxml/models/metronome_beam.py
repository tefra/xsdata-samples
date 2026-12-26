from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.metronome_beam_number import MetronomeBeamNumber


@dataclass(kw_only=True)
class MetronomeBeam:
    class Meta:
        name = "metronome-beam"

    number: MetronomeBeamNumber = field(
        default=MetronomeBeamNumber.VALUE_1,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
