from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.chromatic import Chromatic
from musicxml.models.diatonic import Diatonic
from musicxml.models.double import Double
from musicxml.models.octave_change import OctaveChange


@dataclass(kw_only=True)
class Transpose:
    class Meta:
        name = "transpose"

    number: str | None = field(
        default=None,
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
    diatonic: Diatonic | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    chromatic: Chromatic = field(
        metadata={
            "type": "Element",
        }
    )
    octave_change: OctaveChange | None = field(
        default=None,
        metadata={
            "name": "octave-change",
            "type": "Element",
        },
    )
    double: Double | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
