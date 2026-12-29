from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_group_members import CtGroupMembers

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtLevelGroup:
    class Meta:
        name = "CT_LevelGroup"

    group_members: CtGroupMembers = field(
        metadata={
            "name": "groupMembers",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    unique_name: str = field(
        metadata={
            "name": "uniqueName",
            "type": "Attribute",
        }
    )
    caption: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    unique_parent: str | None = field(
        default=None,
        metadata={
            "name": "uniqueParent",
            "type": "Attribute",
        },
    )
    id: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
