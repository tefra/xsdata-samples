from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StSheetViewType(StrEnum):
    NORMAL = "normal"
    PAGE_BREAK_PREVIEW = "pageBreakPreview"
    PAGE_LAYOUT = "pageLayout"
