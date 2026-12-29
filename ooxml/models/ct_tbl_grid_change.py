from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_markup import CtMarkup
from ooxml.models.ct_tbl_grid_base import CtTblGridBase

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblGridChange(CtMarkup):
    class Meta:
        name = "CT_TblGridChange"

    tbl_grid: CtTblGridBase = field(
        metadata={
            "name": "tblGrid",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
