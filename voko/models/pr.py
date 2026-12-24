from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Pr:
    class Meta:
        name = "pr"

    value: str = field()
