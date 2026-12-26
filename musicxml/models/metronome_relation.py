from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MetronomeRelation:
    class Meta:
        name = "metronome-relation"

    value: str = field()
