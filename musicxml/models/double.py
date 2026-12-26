from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.double_above import DoubleAbove


@dataclass(kw_only=True)
class Double:
    class Meta:
        name = "double"

    above: DoubleAbove | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
