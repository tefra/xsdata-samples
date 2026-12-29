from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


class StBreakBinSub(StrEnum):
    HYPHEN_MINUS_HYPHEN_MINUS = "--"
    HYPHEN_MINUS_PLUS_SIGN = "-+"
    PLUS_SIGN_HYPHEN_MINUS = "+-"
