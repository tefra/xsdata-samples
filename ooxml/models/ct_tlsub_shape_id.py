from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlsubShapeId:
    class Meta:
        name = "CT_TLSubShapeId"

    spid: str = field(
        metadata={
            "type": "Attribute",
        }
    )
