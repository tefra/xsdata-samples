from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Reference:
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
