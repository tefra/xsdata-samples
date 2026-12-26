from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class DisplayStep:
    class Meta:
        name = "display-step"

    value: str = field()
