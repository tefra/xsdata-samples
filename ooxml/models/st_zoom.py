from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StZoom(StrEnum):
    NONE = "none"
    FULL_PAGE = "fullPage"
    BEST_FIT = "bestFit"
    TEXT_FIT = "textFit"
