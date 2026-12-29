from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StFftextType(StrEnum):
    REGULAR = "regular"
    NUMBER = "number"
    DATE = "date"
    CURRENT_TIME = "currentTime"
    CURRENT_DATE = "currentDate"
    CALCULATED = "calculated"
