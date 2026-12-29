from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pages import CtPages
from ooxml.models.ct_range_sets import CtRangeSets

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtConsolidation:
    class Meta:
        name = "CT_Consolidation"

    pages: CtPages | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    range_sets: CtRangeSets = field(
        metadata={
            "name": "rangeSets",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    auto_page: bool = field(
        default=True,
        metadata={
            "name": "autoPage",
            "type": "Attribute",
        },
    )
