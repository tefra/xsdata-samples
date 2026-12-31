from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class StructTypeGroupInterface:
    class Meta:
        global_type = False

    phantom: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
