from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beam_fan import BeamFan
from musicxml.models.beam_number import BeamNumber
from musicxml.models.beam_repeater import BeamRepeater


@dataclass(kw_only=True)
class Beam:
    class Meta:
        name = "beam"

    number: BeamNumber = field(
        default=BeamNumber.VALUE_1,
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
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fan: BeamFan | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    repeater: BeamRepeater | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
