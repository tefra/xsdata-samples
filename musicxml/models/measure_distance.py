from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MeasureDistance:
    class Meta:
        name = "measure-distance"

    value: str = field()
