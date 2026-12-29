from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_cell_merge_track_change import CtCellMergeTrackChange
from ooxml.models.ct_tc_pr_base import CtTcPrBase
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTcPrInner(CtTcPrBase):
    class Meta:
        name = "CT_TcPrInner"

    cell_ins_or_cell_del_or_cell_merge: (
        CtTcPrInner.CellIns
        | CtTcPrInner.CellDel
        | CtCellMergeTrackChange
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "cellIns",
                    "type": ForwardRef("CtTcPrInner.CellIns"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cellDel",
                    "type": ForwardRef("CtTcPrInner.CellDel"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "cellMerge",
                    "type": CtCellMergeTrackChange,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class CellIns(CtTrackChange):
        pass

    @dataclass(kw_only=True)
    class CellDel(CtTrackChange):
        pass
