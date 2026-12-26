from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class First:
    class Meta:
        name = "first"

    value: str = field()
