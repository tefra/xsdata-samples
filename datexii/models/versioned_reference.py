from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class VersionedReference:
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
