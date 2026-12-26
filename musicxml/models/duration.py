from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Duration:
    class Meta:
        name = "duration"

    value: str = field()
