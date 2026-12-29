from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_grid import CtTableGrid
from ooxml.models.ct_table_properties import CtTableProperties
from ooxml.models.ct_table_row import CtTableRow

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTable1:
    class Meta:
        name = "CT_Table"

    tbl_pr: CtTableProperties | None = field(
        default=None,
        metadata={
            "name": "tblPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    tbl_grid: CtTableGrid = field(
        metadata={
            "name": "tblGrid",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    tr: list[CtTableRow] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
