from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_book_view import CtBookView

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtBookViews:
    class Meta:
        name = "CT_BookViews"

    workbook_view: list[CtBookView] = field(
        default_factory=list,
        metadata={
            "name": "workbookView",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
