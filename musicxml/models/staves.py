from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Staves:
    class Meta:
        name = "staves"

    value: str = field()
