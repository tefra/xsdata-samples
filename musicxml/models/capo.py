from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Capo:
    class Meta:
        name = "capo"

    value: str = field()
