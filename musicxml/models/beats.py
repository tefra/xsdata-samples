from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Beats:
    class Meta:
        name = "beats"

    value: str = field()
