from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPageMargins1:
    class Meta:
        name = "CT_PageMargins"

    l: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    r: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    t: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    b: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    header: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    footer: float = field(
        metadata={
            "type": "Attribute",
        }
    )
