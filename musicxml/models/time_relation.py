from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class TimeRelation:
    class Meta:
        name = "time-relation"

    value: str = field()
