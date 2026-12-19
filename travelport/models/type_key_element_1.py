from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.travelport.com/schema/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class TypeKeyElement1:
    class Meta:
        name = "typeKeyElement"

    key: str | None = field(
        default=None,
        metadata={
            "name": "Key",
            "type": "Attribute",
        },
    )
