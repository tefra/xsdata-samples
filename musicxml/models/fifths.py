from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Fifths:
    class Meta:
        name = "fifths"

    value: str = field()
