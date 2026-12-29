from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_group_level import CtGroupLevel

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtGroupLevels:
    class Meta:
        name = "CT_GroupLevels"

    group_level: list[CtGroupLevel] = field(
        default_factory=list,
        metadata={
            "name": "groupLevel",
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
