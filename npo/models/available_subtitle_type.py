from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class AvailableSubtitleType:
    class Meta:
        name = "availableSubtitleType"

    language: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
