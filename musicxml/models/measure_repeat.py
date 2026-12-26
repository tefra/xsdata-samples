from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.measure_repeat_type import MeasureRepeatType


@dataclass(kw_only=True)
class MeasureRepeat:
    class Meta:
        name = "measure-repeat"

    type_value: MeasureRepeatType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    slashes: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
