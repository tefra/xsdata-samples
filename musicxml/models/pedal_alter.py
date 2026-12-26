from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class PedalAlter:
    class Meta:
        name = "pedal-alter"

    value: str = field()
