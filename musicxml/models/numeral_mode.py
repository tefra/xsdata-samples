from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class NumeralMode:
    class Meta:
        name = "numeral-mode"

    value: str = field()
