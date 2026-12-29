from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tbl_grid_col import CtTblGridCol

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblGridBase:
    class Meta:
        name = "CT_TblGridBase"

    grid_col: list[CtTblGridCol] = field(
        default_factory=list,
        metadata={
            "name": "gridCol",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
