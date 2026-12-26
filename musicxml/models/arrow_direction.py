from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ArrowDirection:
    class Meta:
        name = "arrow-direction"

    value: str = field()
