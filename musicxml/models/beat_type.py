from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class BeatType:
    class Meta:
        name = "beat-type"

    value: str = field()
