from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class TuningAlter:
    class Meta:
        name = "tuning-alter"

    value: str = field()
