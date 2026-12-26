from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Ipa:
    class Meta:
        name = "ipa"

    value: str = field()
