from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class PageHeight:
    class Meta:
        name = "page-height"

    value: str = field()
