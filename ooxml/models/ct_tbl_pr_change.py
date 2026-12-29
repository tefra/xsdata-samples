from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tbl_pr_base import CtTblPrBase
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblPrChange(CtTrackChange):
    class Meta:
        name = "CT_TblPrChange"

    tbl_pr: CtTblPrBase = field(
        metadata={
            "name": "tblPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
