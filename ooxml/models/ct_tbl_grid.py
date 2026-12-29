from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tbl_grid_base import CtTblGridBase
from ooxml.models.ct_tbl_grid_change import CtTblGridChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblGrid(CtTblGridBase):
    class Meta:
        name = "CT_TblGrid"

    tbl_grid_change: CtTblGridChange | None = field(
        default=None,
        metadata={
            "name": "tblGridChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
