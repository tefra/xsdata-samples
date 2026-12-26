from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beat_type import BeatType
from musicxml.models.beats import Beats
from musicxml.models.interchangeable_separator import InterchangeableSeparator
from musicxml.models.interchangeable_symbol import InterchangeableSymbol
from musicxml.models.time_relation import TimeRelation


@dataclass(kw_only=True)
class Interchangeable:
    class Meta:
        name = "interchangeable"

    symbol: InterchangeableSymbol | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    separator: InterchangeableSeparator | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    time_relation: TimeRelation | None = field(
        default=None,
        metadata={
            "name": "time-relation",
            "type": "Element",
        },
    )
    beats: list[Beats] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "sequence": 1,
        },
    )
    beat_type: list[BeatType] = field(
        default_factory=list,
        metadata={
            "name": "beat-type",
            "type": "Element",
            "min_occurs": 1,
            "sequence": 1,
        },
    )
