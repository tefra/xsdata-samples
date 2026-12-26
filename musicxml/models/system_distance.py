from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class SystemDistance:
    class Meta:
        name = "system-distance"

    value: str = field()
