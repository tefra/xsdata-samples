from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StSortBy(StrEnum):
    VALUE = "value"
    CELL_COLOR = "cellColor"
    FONT_COLOR = "fontColor"
    ICON = "icon"
