from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class TopSystemDistance:
    class Meta:
        name = "top-system-distance"

    value: str = field()
