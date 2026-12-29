from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtSdname:
    class Meta:
        name = "CT_SDName"

    lang: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    val: str = field(
        metadata={
            "type": "Attribute",
        }
    )
