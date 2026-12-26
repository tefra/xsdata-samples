from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.measure_distance import MeasureDistance


@dataclass(kw_only=True)
class MeasureLayout:
    class Meta:
        name = "measure-layout"

    measure_distance: MeasureDistance | None = field(
        default=None,
        metadata={
            "name": "measure-distance",
            "type": "Element",
        },
    )
