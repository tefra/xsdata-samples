from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class CreditType:
    class Meta:
        name = "credit-type"

    value: str = field()
