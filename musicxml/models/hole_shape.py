from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class HoleShape:
    class Meta:
        name = "hole-shape"

    value: str = field()
