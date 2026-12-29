from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtSddescription:
    class Meta:
        name = "CT_SDDescription"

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
