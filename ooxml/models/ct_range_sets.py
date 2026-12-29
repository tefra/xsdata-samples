from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_range_set import CtRangeSet

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRangeSets:
    class Meta:
        name = "CT_RangeSets"

    range_set: list[CtRangeSet] = field(
        default_factory=list,
        metadata={
            "name": "rangeSet",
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
