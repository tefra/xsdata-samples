from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


class StVerticalAnchor(StrEnum):
    MARGIN = "margin"
    PAGE = "page"
    TEXT = "text"
    LINE = "line"
