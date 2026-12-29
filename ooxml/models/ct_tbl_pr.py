from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tbl_pr_base import CtTblPrBase
from ooxml.models.ct_tbl_pr_change import CtTblPrChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblPr(CtTblPrBase):
    class Meta:
        name = "CT_TblPr"

    tbl_pr_change: CtTblPrChange | None = field(
        default=None,
        metadata={
            "name": "tblPrChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
