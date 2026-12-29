from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell_watch import CtCellWatch

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellWatches:
    class Meta:
        name = "CT_CellWatches"

    cell_watch: list[CtCellWatch] = field(
        default_factory=list,
        metadata={
            "name": "cellWatch",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
