from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.bass_alter import BassAlter
from musicxml.models.bass_arrangement import BassArrangement
from musicxml.models.bass_separator import BassSeparator
from musicxml.models.bass_step import BassStep


@dataclass(kw_only=True)
class Bass:
    class Meta:
        name = "bass"

    arrangement: BassArrangement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bass_separator: BassSeparator | None = field(
        default=None,
        metadata={
            "name": "bass-separator",
            "type": "Element",
        },
    )
    bass_step: BassStep = field(
        metadata={
            "name": "bass-step",
            "type": "Element",
        }
    )
    bass_alter: BassAlter | None = field(
        default=None,
        metadata={
            "name": "bass-alter",
            "type": "Element",
        },
    )
