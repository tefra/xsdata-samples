from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tbl_pr_ex_base import CtTblPrExBase
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblPrExChange(CtTrackChange):
    class Meta:
        name = "CT_TblPrExChange"

    tbl_pr_ex: CtTblPrExBase = field(
        metadata={
            "name": "tblPrEx",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
