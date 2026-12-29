from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_col import CtTableCol

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableGrid:
    class Meta:
        name = "CT_TableGrid"

    grid_col: list[CtTableCol] = field(
        default_factory=list,
        metadata={
            "name": "gridCol",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
