from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StPrintError(StrEnum):
    DISPLAYED = "displayed"
    BLANK = "blank"
    DASH = "dash"
    NA = "NA"
