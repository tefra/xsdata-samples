from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_calculated_member import CtCalculatedMember

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCalculatedMembers:
    class Meta:
        name = "CT_CalculatedMembers"

    calculated_member: list[CtCalculatedMember] = field(
        default_factory=list,
        metadata={
            "name": "calculatedMember",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
