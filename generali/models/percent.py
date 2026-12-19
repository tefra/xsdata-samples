from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Percent:
    class Meta:
        name = "percent"

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Element",
        }
    )
    description: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
