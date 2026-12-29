from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_merge_cell import CtMergeCell

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMergeCells:
    class Meta:
        name = "CT_MergeCells"

    merge_cell: list[CtMergeCell] = field(
        default_factory=list,
        metadata={
            "name": "mergeCell",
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
