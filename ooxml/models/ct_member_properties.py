from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_member_property import CtMemberProperty

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMemberProperties:
    class Meta:
        name = "CT_MemberProperties"

    mp: list[CtMemberProperty] = field(
        default_factory=list,
        metadata={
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
