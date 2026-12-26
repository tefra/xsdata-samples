from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Syllabic:
    class Meta:
        name = "syllabic"

    value: str = field()
