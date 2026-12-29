from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtCategory:
    class Meta:
        name = "CT_Category"

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    pri: int = field(
        metadata={
            "type": "Attribute",
        }
    )
