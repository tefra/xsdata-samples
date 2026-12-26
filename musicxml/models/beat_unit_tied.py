from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beat_unit import BeatUnit
from musicxml.models.beat_unit_dot import BeatUnitDot


@dataclass(kw_only=True)
class BeatUnitTied:
    class Meta:
        name = "beat-unit-tied"

    beat_unit: BeatUnit = field(
        metadata={
            "name": "beat-unit",
            "type": "Element",
        }
    )
    beat_unit_dot: list[BeatUnitDot] = field(
        default_factory=list,
        metadata={
            "name": "beat-unit-dot",
            "type": "Element",
        },
    )
