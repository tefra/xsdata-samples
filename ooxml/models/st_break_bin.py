from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


class StBreakBin(StrEnum):
    BEFORE = "before"
    AFTER = "after"
    REPEAT = "repeat"
