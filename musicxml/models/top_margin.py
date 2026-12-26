from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class TopMargin:
    class Meta:
        name = "top-margin"

    value: str = field()
