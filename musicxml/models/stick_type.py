from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class StickType:
    class Meta:
        name = "stick-type"

    value: str = field()
