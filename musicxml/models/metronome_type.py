from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MetronomeType:
    class Meta:
        name = "metronome-type"

    value: str = field()
