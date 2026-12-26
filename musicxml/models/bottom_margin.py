from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class BottomMargin:
    class Meta:
        name = "bottom-margin"

    value: str = field()
