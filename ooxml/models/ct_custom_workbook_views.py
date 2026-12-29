from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_workbook_view import CtCustomWorkbookView

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomWorkbookViews:
    class Meta:
        name = "CT_CustomWorkbookViews"

    custom_workbook_view: list[CtCustomWorkbookView] = field(
        default_factory=list,
        metadata={
            "name": "customWorkbookView",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
