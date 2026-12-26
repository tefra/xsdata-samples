from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class HoleType:
    class Meta:
        name = "hole-type"

    value: str = field()
