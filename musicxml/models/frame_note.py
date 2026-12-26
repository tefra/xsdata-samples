from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.barre import Barre
from musicxml.models.fingering import Fingering
from musicxml.models.fret import Fret
from musicxml.models.string import String


@dataclass(kw_only=True)
class FrameNote:
    class Meta:
        name = "frame-note"

    string: String = field(
        metadata={
            "type": "Element",
        }
    )
    fret: Fret = field(
        metadata={
            "type": "Element",
        }
    )
    fingering: Fingering | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    barre: Barre | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
