from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class BeatUnit:
    class Meta:
        name = "beat-unit"

    value: str = field()
