from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Instruments:
    class Meta:
        name = "instruments"

    value: str = field()
