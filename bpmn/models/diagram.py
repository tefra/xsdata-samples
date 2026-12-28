from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.omg.org/spec/DD/20100524/DI"


@dataclass(kw_only=True)
class Diagram:
    class Meta:
        namespace = "http://www.omg.org/spec/DD/20100524/DI"

    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    documentation: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    resolution: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
