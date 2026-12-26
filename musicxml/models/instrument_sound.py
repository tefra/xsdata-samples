from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class InstrumentSound:
    class Meta:
        name = "instrument-sound"

    value: str = field()
