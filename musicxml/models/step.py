from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Step:
    class Meta:
        name = "step"

    value: str = field()
