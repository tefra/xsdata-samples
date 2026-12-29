from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtGroupMember:
    class Meta:
        name = "CT_GroupMember"

    unique_name: str = field(
        metadata={
            "name": "uniqueName",
            "type": "Attribute",
        }
    )
    group: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
