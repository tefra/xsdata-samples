from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class InstrumentAbbreviation:
    class Meta:
        name = "instrument-abbreviation"

    value: str = field()
