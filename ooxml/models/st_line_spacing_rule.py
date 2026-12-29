from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StLineSpacingRule(StrEnum):
    AUTO = "auto"
    EXACT = "exact"
    AT_LEAST = "atLeast"
