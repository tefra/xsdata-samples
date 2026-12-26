from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Ensemble:
    class Meta:
        name = "ensemble"

    value: str = field()
