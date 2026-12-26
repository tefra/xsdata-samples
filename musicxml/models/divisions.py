from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Divisions:
    class Meta:
        name = "divisions"

    value: str = field()
