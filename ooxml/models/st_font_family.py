from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StFontFamily(StrEnum):
    DECORATIVE = "decorative"
    MODERN = "modern"
    ROMAN = "roman"
    SCRIPT = "script"
    SWISS = "swiss"
    AUTO = "auto"
