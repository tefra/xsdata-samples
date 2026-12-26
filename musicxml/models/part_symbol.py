from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class PartSymbol:
    class Meta:
        name = "part-symbol"

    top_staff: str | None = field(
        default=None,
        metadata={
            "name": "top-staff",
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    bottom_staff: str | None = field(
        default=None,
        metadata={
            "name": "bottom-staff",
            "type": "Attribute",
        },
    )
    value: str = field()
