from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class PageWidth:
    class Meta:
        name = "page-width"

    value: str = field()
