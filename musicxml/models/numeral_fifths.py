from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class NumeralFifths:
    class Meta:
        name = "numeral-fifths"

    value: str = field()
