from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Diatonic:
    class Meta:
        name = "diatonic"

    value: str = field()
