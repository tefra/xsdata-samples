from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell_smart_tag import CtCellSmartTag

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellSmartTags:
    class Meta:
        name = "CT_CellSmartTags"

    cell_smart_tag: list[CtCellSmartTag] = field(
        default_factory=list,
        metadata={
            "name": "cellSmartTag",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    r: str = field(
        metadata={
            "type": "Attribute",
        }
    )
