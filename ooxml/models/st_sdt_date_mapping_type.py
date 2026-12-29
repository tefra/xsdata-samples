from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StSdtDateMappingType(StrEnum):
    TEXT = "text"
    DATE = "date"
    DATE_TIME = "dateTime"
