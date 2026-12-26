from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class SlashType1:
    class Meta:
        name = "slash-type"

    value: str = field()
