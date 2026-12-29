from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StComments(StrEnum):
    COMM_NONE = "commNone"
    COMM_INDICATOR = "commIndicator"
    COMM_IND_AND_COMMENT = "commIndAndComment"
