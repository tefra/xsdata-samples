from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class LeftMargin:
    class Meta:
        name = "left-margin"

    value: str = field()
