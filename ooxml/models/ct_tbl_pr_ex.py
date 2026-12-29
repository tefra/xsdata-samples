from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tbl_pr_ex_base import CtTblPrExBase
from ooxml.models.ct_tbl_pr_ex_change import CtTblPrExChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblPrEx(CtTblPrExBase):
    class Meta:
        name = "CT_TblPrEx"

    tbl_pr_ex_change: CtTblPrExChange | None = field(
        default=None,
        metadata={
            "name": "tblPrExChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
