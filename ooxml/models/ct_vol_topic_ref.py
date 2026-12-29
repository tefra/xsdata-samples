from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtVolTopicRef:
    class Meta:
        name = "CT_VolTopicRef"

    r: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    s: int = field(
        metadata={
            "type": "Attribute",
        }
    )
