from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.first import First
from musicxml.models.second import Second
from musicxml.models.straight import Straight
from musicxml.models.swing_style import SwingStyle
from musicxml.models.swing_type import SwingType


@dataclass(kw_only=True)
class Swing:
    class Meta:
        name = "swing"

    choice: list[Straight | First | Second | SwingType] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "straight",
                    "type": Straight,
                },
                {
                    "name": "first",
                    "type": First,
                },
                {
                    "name": "second",
                    "type": Second,
                },
                {
                    "name": "swing-type",
                    "type": SwingType,
                },
            ),
            "min_occurs": 1,
            "max_occurs": 3,
        },
    )
    swing_style: SwingStyle | None = field(
        default=None,
        metadata={
            "name": "swing-style",
            "type": "Element",
        },
    )
