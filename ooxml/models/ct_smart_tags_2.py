from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell_smart_tags import CtCellSmartTags

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSmartTags2:
    class Meta:
        name = "CT_SmartTags"

    cell_smart_tags: list[CtCellSmartTags] = field(
        default_factory=list,
        metadata={
            "name": "cellSmartTags",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
