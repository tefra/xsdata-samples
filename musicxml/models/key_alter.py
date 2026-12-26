from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class KeyAlter:
    class Meta:
        name = "key-alter"

    value: str = field()
