from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class InstrumentName:
    class Meta:
        name = "instrument-name"

    value: str = field()
