from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StCellComments(StrEnum):
    NONE = "none"
    AS_DISPLAYED = "asDisplayed"
    AT_END = "atEnd"
