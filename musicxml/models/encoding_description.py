from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class EncodingDescription:
    class Meta:
        name = "encoding-description"

    value: str = field()
