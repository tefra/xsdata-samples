from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMember:
    class Meta:
        name = "CT_Member"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
