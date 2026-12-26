from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class SemiPitched:
    class Meta:
        name = "semi-pitched"

    value: str = field()
