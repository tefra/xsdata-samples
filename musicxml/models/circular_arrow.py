from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class CircularArrow:
    class Meta:
        name = "circular-arrow"

    value: str = field()
