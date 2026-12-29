from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StQualifier(StrEnum):
    DOUBLE_QUOTE = "doubleQuote"
    SINGLE_QUOTE = "singleQuote"
    NONE = "none"
