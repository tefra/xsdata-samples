from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class MultilingualStringValue:
    value: str = field(
        metadata={
            "max_length": 1024,
        }
    )
    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
