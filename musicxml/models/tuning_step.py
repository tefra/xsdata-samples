from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class TuningStep:
    class Meta:
        name = "tuning-step"

    value: str = field()
