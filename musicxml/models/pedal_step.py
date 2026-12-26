from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class PedalStep:
    class Meta:
        name = "pedal-step"

    value: str = field()
