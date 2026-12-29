from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_sheet_view import CtCustomSheetView

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomSheetViews:
    class Meta:
        name = "CT_CustomSheetViews"

    custom_sheet_view: list[CtCustomSheetView] = field(
        default_factory=list,
        metadata={
            "name": "customSheetView",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
