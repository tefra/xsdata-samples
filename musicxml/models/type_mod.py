from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.type_size import TypeSize


@dataclass(kw_only=True)
class Type:
    class Meta:
        name = "type"

    size: TypeSize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
