from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class EncodingDate:
    class Meta:
        name = "encoding-date"

    value: str = field()
