from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Second:
    class Meta:
        name = "second"

    value: str = field()
