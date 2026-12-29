from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPageMargins2:
    class Meta:
        name = "CT_PageMargins"

    left: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    right: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    top: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    bottom: float = field(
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
