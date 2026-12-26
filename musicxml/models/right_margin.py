from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class RightMargin:
    class Meta:
        name = "right-margin"

    value: str = field()
