from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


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
